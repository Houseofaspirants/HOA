/* clean-links.mjs - rewrite internal links from "page.html" to the clean URL "page".
 *
 * Vercel serves the site with cleanUrls:true, so every "page.html" link answers
 * with a 308 redirect to "/page". Google Search Console then reports those .html
 * addresses as "Page with redirect" and spends crawl time on them. This pass
 * points every internal href straight at the clean address.
 *
 * Only plain hrefs to files that exist are touched; templated names (${...}),
 * external URLs and non-href strings are left alone.
 * Run on its own (`node scripts/clean-links.mjs`) or via build-index.mjs.
 */
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { adsAllowed } from "./ad_policy.mjs";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
// Google AdSense site code (publisher ID is public; it appears on every page that shows ads).
const ADSENSE = `<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-7889829175568995" crossorigin="anonymous"></script>`;
// dist/ is build_cf.mjs's finished copy: rewriting it would change what is deployed after the gate.
const SKIP = new Set(["node_modules", ".git", "content", "scripts", "templates", "data", "config", "Claude outputs", "dist"]);
/* Asset versioning: every page asks for assets/js/*.js and assets/css/*.css as
   "?v=<n>", n being the number in sw.js's VERSION (hoa-v93 -> 93). A release
   bumps VERSION, so every page's script and style URLs change with it and a
   returning visitor's first page view fetches the new code - no browser or
   service-worker cache can answer with the old file under the new URL. */
const SW_VERSION = (fs.readFileSync(path.join(ROOT, "sw.js"), "utf8")
  .match(/const VERSION = "hoa-v(\d+)"/) || [])[1];
if (!SW_VERSION) throw new Error("clean-links: sw.js VERSION (hoa-vNN) not found");
/* A link to a page the owner removed (config/site-pages.json -> retired) is
   written as a link to its replacement, so an old link typed into a new note
   never sends a reader through a redirect. */
const RETIRED = Object.assign({}, ...JSON.parse(fs.readFileSync(
  path.join(ROOT, "config", "site-pages.json"), "utf8")).retired.map((g) => g.redirects));
const RETIRED_RE = /(\bhref=)(["'])(\/|\.\/)?((?:pa\/)?[a-z0-9-]+)(?:\.html)?(?=[?#"'])/g;
const ASSET_RE = /(\b(?:src|href)=")((?:\.{0,2}\/)*assets\/(?:js|css)\/[A-Za-z0-9_.-]+\.(?:js|css))(?:\?v=[A-Za-z0-9_.-]*)?"/g;
const RE = /(\bhref=|data-subject-base=)(["'`])((?:\.\/|\/)?(?:[A-Za-z0-9_-]+\/)*)([A-Za-z0-9_.-]+)\.html(?=[?#"'`])/g;

function files(dir, out = []) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    if (e.name.startsWith(".") || SKIP.has(e.name)) continue;
    const p = path.join(dir, e.name);
    if (e.isDirectory()) files(p, out);
    else if (e.name.endsWith(".html") || (e.name.endsWith(".js") && p.includes(`${path.sep}assets${path.sep}js${path.sep}`))) out.push(p);
  }
  return out;
}

export function cleanLinks({ quiet = false } = {}) {
  let changedFiles = 0, changedLinks = 0;
  for (const f of files(ROOT)) {
    const src = fs.readFileSync(f, "utf8");
    let out = src;
    // Content pages get the AdSense code once, just before </head>; thin and
    // tool pages never keep it (scripts/ad_policy.mjs).
    if (f.endsWith(".html") && out.includes("</head>")) {
      const rel = path.relative(ROOT, f).split(path.sep).join("/");
      if (!adsAllowed(rel, out)) out = out.replaceAll(`  ${ADSENSE}\n`, "").replaceAll(ADSENSE, "");
      else if (!out.includes("adsbygoogle.js")) out = out.replace("</head>", `  ${ADSENSE}\n</head>`);
    }
    if (f.endsWith(".html")) out = out.replace(ASSET_RE, `$1$2?v=${SW_VERSION}"`);
    out = out.replace(RETIRED_RE, (m, attr, q, lead, page) => {
      const to = RETIRED[`/${page}`];
      if (!to || fs.existsSync(path.join(ROOT, `${page}.html`))) return m;
      changedLinks++;
      return `${attr}${q}${lead || ""}${to.slice(1)}`;
    });
    out = out.replace(RE, (m, attr, q, prefix, name) => {
      // Resolve against the site root (Punjabi pages use <base href="/">).
      const target = path.join(ROOT, prefix.replace(/^\.?\//, ""), `${name}.html`);
      if (!fs.existsSync(target)) return m;
      changedLinks++;
      if (name === "index") return `${attr}${q}${prefix || "./"}`;
      return `${attr}${q}${prefix}${name}`;
    });
    if (out !== src) { fs.writeFileSync(f, out); changedFiles++; }
  }
  if (!quiet) console.log(`  clean-links: ${changedLinks} link(s) in ${changedFiles} file(s) -> clean URLs`);
  return { changedFiles, changedLinks };
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) cleanLinks();
