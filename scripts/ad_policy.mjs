/* ad_policy.mjs - which pages may carry the AdSense code.
 *
 * AdSense rejected the site for "low-value content", and Google's publisher
 * policies bar ads on screens without publisher content. So the code goes on
 * indexed content pages only: never on a noindex page (thin template families,
 * data/noindex.json) and never on the tool screens in config/ad-policy.json.
 *
 * Used by clean-links.mjs (adds / removes the code) and deploy_gate.mjs (checks).
 */
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

export const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const json = (f) => JSON.parse(fs.readFileSync(path.join(ROOT, f), "utf8"));
const NI = json("data/noindex.json");
const NO_ADS = new Set(json("config/ad-policy.json").noAds);

// Same matcher as scripts/index_policy.py: * = any characters except "/".
const esc = (t) => t.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
const THIN = (NI.patterns || []).map((g) => new RegExp(
  "^" + String(typeof g === "object" ? g.glob : g).split("*").map(esc).join("[^/]*") + "$"));
const LISTED = new Set([...(NI.pages || []), ...(NI.emptyHubs || [])]);

/** True when data/noindex.json keeps this file (relative, "/" separators) out of Google. */
export const mustNoindex = (rel) => LISTED.has(rel) || THIN.some((r) => r.test(rel));

export const hasNoindex = (html) => /<meta name="robots" content="[^"]*noindex/i.test(html);

/** True when this page may carry the AdSense code. */
export const adsAllowed = (rel, html) =>
  !hasNoindex(html) && !mustNoindex(rel) && !NO_ADS.has(rel.replace(/^pa\//, ""));
