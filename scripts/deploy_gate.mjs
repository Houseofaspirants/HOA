#!/usr/bin/env node
/* deploy_gate.mjs - the last check before the site goes live.
 *
 *   node scripts/deploy_gate.mjs
 *
 * build_cf.mjs runs this first, so it guards every deploy: publish.sh on the
 * Mac AND Cloudflare's own build after a push from GitHub Desktop, which used
 * to deploy whatever was committed (on 25 Dec 2026 a half-finished build put
 * 534 thin pages back in Google's index). On a failure nothing is deployed and
 * the live site stays as it was.
 *
 *   1. every page data/noindex.json names says noindex
 *   2. the AdSense code is on every content page and on no thin / tool page
 *   3. sitemap.xml lists no noindex page and no missing page
 *   4. no two indexed pages share a <title>
 *   5. every page belongs to a section of the top menu and no removed page is
 *      back (config/site-pages.json, the owner's list)
 *   6. scripts/seo_check.py and scripts/site_check.py pass
 */
import { execFile, execFileSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { ROOT, adsAllowed, hasNoindex, mustNoindex } from "./ad_policy.mjs";

const NOT_SITE = /^(\.|content\/|scripts\/|templates\/|config\/|data\/|dist\/|node_modules\/)/;
const pages = execFileSync("git", ["ls-files", "-z", "*.html"],
  { cwd: ROOT, maxBuffer: 64 * 1024 * 1024 }).toString("utf8").split("\0")
  .filter((f) => f && !NOT_SITE.test(f) && fs.existsSync(path.join(ROOT, f)));

const errors = [];
/* The owner's rule of 25 Dec 2026: the site holds what the top menu has and
   nothing else. A builder that starts writing a new kind of page stops here. */
const site = JSON.parse(fs.readFileSync(path.join(ROOT, "config", "site-pages.json"), "utf8"));
const allowed = Object.values(site.sections).flat().map((g) =>
  new RegExp(`^${g.split("*").map((x) => x.replace(/[.+?^${}()|[\]\\]/g, "\\$&")).join("[^/]*")}$`));
const emptyCategories = new Set(JSON.parse(fs.readFileSync(path.join(ROOT, "data", "index.json"), "utf8"))
  .subjects.flatMap((s) => (s.categories || []).filter((c) => !(c.topics || []).length)
    .map((c) => `category-${s.id}-${c.id}.html`)));
for (const f of pages) {
  if (/^google[0-9a-f]+\.html$/.test(f)) continue;       // Search Console's token file
  if (!allowed.some((r) => r.test(f)))
    errors.push(`${f}: not a page of any menu section (config/site-pages.json)`);
  else if (emptyCategories.has(f)) errors.push(`${f}: MCQ category page with no question set`);
}
const noindexed = new Set();
const titles = new Map();
for (const f of pages) {
  const html = fs.readFileSync(path.join(ROOT, f), "utf8");
  if (!html.includes("</head>")) continue;             // Search Console's token file
  if (/^(pa\/)?study-/.test(f) && html.includes('<div class="empty-state">'))
    errors.push(`${f}: study page with no note on it`);
  const noindex = hasNoindex(html);
  if (noindex) noindexed.add(f);
  if (mustNoindex(f) && !noindex) errors.push(`${f}: listed in data/noindex.json but open to Google`);
  const ads = html.includes("adsbygoogle.js");
  if (ads && !adsAllowed(f, html)) errors.push(`${f}: AdSense code on a thin or tool page`);
  if (!ads && adsAllowed(f, html)) errors.push(`${f}: content page without the AdSense code`);
  if (!noindex && f !== "404.html") {
    const t = (html.match(/<title>([^<]*)<\/title>/) || [])[1]?.trim().toLowerCase();
    if (t && titles.has(t)) errors.push(`${f}: same title as ${titles.get(t)}`);
    else if (t) titles.set(t, f);
  }
}

const onDisk = new Set(pages);
for (const [, raw] of fs.readFileSync(path.join(ROOT, "sitemap.xml"), "utf8")
  .matchAll(/<loc>https:\/\/houseofaspirants\.in\/?([^<]*)<\/loc>/g)) {
  const rel = decodeURIComponent(raw.replace(/&amp;/g, "&")).replace(/\/$/, "");
  const file = !rel ? "index.html" : onDisk.has(`${rel}.html`) ? `${rel}.html` : `${rel}/index.html`;
  if (!onDisk.has(file)) errors.push(`sitemap.xml: /${rel} has no page`);
  else if (noindexed.has(file)) errors.push(`sitemap.xml: /${rel} says noindex`);
}

const runPy = (script) => new Promise((done) => {
  execFile("python3", [`scripts/${script}`], { cwd: ROOT, maxBuffer: 64 * 1024 * 1024 },
    (err, out, stderr) => {
      if (err?.code === "ENOENT") console.warn(`  deploy gate: python3 not found, ${script} skipped`);
      else if (err) errors.push(`${script} failed:\n${`${out}\n${stderr}`.trim().split("\n").slice(-12).join("\n")}`);
      done();
    });
});
await Promise.all(["seo_check.py", "site_check.py"].map(runPy));

if (errors.length) {
  console.error(`\nDEPLOY STOPPED - ${errors.length} problem(s); the live site is unchanged.`);
  for (const e of errors.slice(0, 25)) console.error(`  ✗ ${e}`);
  if (errors.length > 25) console.error(`  … and ${errors.length - 25} more`);
  console.error("Fix: run `npm run publish`, then push again.\n");
  process.exit(1);
}
console.log(`  deploy gate OK (${pages.length} pages, ${noindexed.size} noindex)`);
