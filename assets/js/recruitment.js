// @ts-check
/* ============================================================================
 * recruitment.js | House of Aspirants - recruitment pages and recruitment.html
 * ----------------------------------------------------------------------------
 * The pages are static and never depend on the day they were built, so every
 * date-dependent bit is worked out here, in India time:
 *
 *   [data-rec-status]   "Open · 9 days left" / "Opens soon" / "Closed"
 *   [data-rec-calc]     age on the notification's cut-off date, by category
 *   [data-rec-list]     hub filters (status, level, department, qualification),
 *                       open forms first by nearest last date
 *   [data-rec-soon]     forms whose last date is within 7 days
 *
 * Without JavaScript the pages still show every date and every recruitment.
 * ========================================================================== */
(() => {
  "use strict";

  const DAY = 86400000;

  /** Today's date in India as a UTC-midnight timestamp. */
  function todayIST() {
    const now = new Date(Date.now() + 5.5 * 3600000);
    return Date.UTC(now.getUTCFullYear(), now.getUTCMonth(), now.getUTCDate());
  }

  /** @param {string} iso */
  function day(iso) {
    const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso || "");
    return m ? Date.UTC(+m[1], +m[2] - 1, +m[3]) : NaN;
  }

  /**
   * @param {string} open
   * @param {string} last
   * @returns {{state: string, left: number}}
   */
  function statusOf(open, last) {
    const t = todayIST();
    const o = day(open), l = day(last);
    if (isNaN(l)) return { state: "", left: 0 };
    if (!isNaN(o) && t < o) return { state: "upcoming", left: Math.round((o - t) / DAY) };
    if (t <= l) return { state: "open", left: Math.round((l - t) / DAY) };
    return { state: "closed", left: 0 };
  }

  /** @param {HTMLElement} el */
  function paintStatus(el) {
    const s = statusOf(el.dataset.open || "", el.dataset.last || "");
    if (!s.state) return s;
    const label = el.dataset["l" + s.state[0].toUpperCase() + s.state.slice(1)] || s.state;
    let text = label;
    if (s.state === "open") text += " · " + s.left + " " + (el.dataset.lDays || "days left");
    el.textContent = text;
    el.classList.add("rec-" + s.state);
    if (s.state === "open" && s.left <= 3) el.classList.add("rec-urgent");
    return s;
  }

  document.querySelectorAll("[data-rec-status]").forEach((el) => paintStatus(/** @type {HTMLElement} */ (el)));

  /* ---- age checker --------------------------------------------------- */
  document.querySelectorAll("[data-rec-calc]").forEach((box) => {
    const raw = box.querySelector("[data-rec-calc-data]");
    if (!raw) return;
    /** @type {{on:string,min:number|null,max:number|null,relax:{c:string,upper:number|null,years:number|null}[],lang:string}} */
    const d = JSON.parse(raw.textContent || "{}");
    const pa = d.lang === "pa";
    const dob = /** @type {HTMLInputElement} */ (box.querySelector("[data-rec-dob]"));
    const cat = /** @type {HTMLSelectElement} */ (box.querySelector("[data-rec-cat]"));
    const out = /** @type {HTMLElement} */ (box.querySelector("[data-rec-out]"));
    const go = box.querySelector("[data-rec-go]");
    if (!dob || !cat || !out || !go) return;

    /** Whole years, months, days between birth and the cut-off date. */
    function ageOn(birth, on) {
      let y = on.getUTCFullYear() - birth.getUTCFullYear();
      let m = on.getUTCMonth() - birth.getUTCMonth();
      let dd = on.getUTCDate() - birth.getUTCDate();
      if (dd < 0) {
        m -= 1;
        dd += new Date(Date.UTC(on.getUTCFullYear(), on.getUTCMonth(), 0)).getUTCDate();
      }
      if (m < 0) { y -= 1; m += 12; }
      return { y, m, d: dd };
    }

    function run() {
      const b = day(dob.value), on = day(d.on);
      if (isNaN(b) || isNaN(on)) { out.textContent = ""; return; }
      const a = ageOn(new Date(b), new Date(on));
      let max = d.max;
      const r = d.relax[+cat.value];
      if (r) {
        if (r.upper != null) max = r.upper;
        else if (r.years != null && max != null) max = max + r.years;
      }
      const exact = pa
        ? `${a.y} ਸਾਲ ${a.m} ਮਹੀਨੇ ${a.d} ਦਿਨ`
        : `${a.y} years ${a.m} months ${a.d} days`;
      let ok = true, why = "";
      // Age limits read "18 to 37": 37 years and some days is still 37.
      if (d.min != null && a.y < d.min) { ok = false; why = pa ? `ਘੱਟੋ-ਘੱਟ ${d.min} ਸਾਲ ਚਾਹੀਦੀ ਹੈ` : `the minimum is ${d.min}`; }
      if (max != null && a.y > max) { ok = false; why = pa ? `ਵੱਧ ਤੋਂ ਵੱਧ ${max} ਸਾਲ ਹੈ` : `the maximum is ${max}`; }
      out.className = "rec-calc-out " + (ok ? "rec-ok" : "rec-no");
      out.textContent = pa
        ? `ਕੱਟ-ਆਫ ਤਾਰੀਖ ਨੂੰ ਤੁਹਾਡੀ ਉਮਰ: ${exact}। ` + (ok ? "ਤੁਸੀਂ ਉਮਰ ਹੱਦ ਵਿੱਚ ਹੋ।" : `ਤੁਸੀਂ ਉਮਰ ਹੱਦ ਤੋਂ ਬਾਹਰ ਹੋ: ${why}।`)
        : `Your age on the cut-off date: ${exact}. ` + (ok ? "You are within the age limit." : `You are outside the age limit: ${why}.`);
    }
    go.addEventListener("click", run);
    dob.addEventListener("change", run);
    cat.addEventListener("change", run);
  });

  /* ---- hub: filters, order, closing soon ------------------------------- */
  const list = document.querySelector("[data-rec-list]");
  if (!list) return;
  const cards = /** @type {HTMLElement[]} */ (Array.from(list.querySelectorAll("[data-rec-card]")));
  const rank = { open: 0, upcoming: 1, closed: 2, "": 3 };
  const info = new Map();
  cards.forEach((c) => info.set(c, statusOf(c.dataset.open || "", c.dataset.last || "")));
  cards.sort((a, b) => {
    const x = info.get(a), y = info.get(b);
    if (rank[x.state] !== rank[y.state]) return rank[x.state] - rank[y.state];
    const la = a.dataset.last || "", lb = b.dataset.last || "";
    // open / upcoming: nearest last date first; closed: most recent first
    return x.state === "closed" ? lb.localeCompare(la) : la.localeCompare(lb);
  });
  cards.forEach((c) => list.appendChild(c));

  const soon = document.querySelector("[data-rec-soon]");
  if (soon) {
    const near = cards.filter((c) => info.get(c).state === "open" && info.get(c).left <= 7);
    const wrap = /** @type {HTMLElement|null} */ (document.querySelector("[data-rec-soon-wrap]"));
    if (near.length) {
      if (wrap) wrap.hidden = false;
      soon.innerHTML = "";
      near.slice(0, 6).forEach((c) => soon.appendChild(c.cloneNode(true)));
      soon.querySelectorAll("[data-rec-card]").forEach((c) => c.removeAttribute("data-rec-card"));
    }
  }

  /** @type {Record<string,string>} */
  const active = { status: "current", level: "", sector: "", qual: "" };
  /**
   * "current" = open now or opening soon. It is the default, so a new notice
   * shows from the day its page goes up, not only once its form opens.
   * @param {string} state
   */
  const inStatus = (state) => !active.status || state === active.status
    || (active.status === "current" && (state === "open" || state === "upcoming"));
  // Nothing open or upcoming: start on "All" rather than an empty list.
  if (!cards.some((c) => inStatus(info.get(c).state))) active.status = "";
  const empty = /** @type {HTMLElement|null} */ (document.querySelector("[data-rec-empty]"));

  function apply() {
    let shown = 0;
    cards.forEach((c) => {
      const ok = inStatus(info.get(c).state)
        && (!active.level || c.dataset.level === active.level)
        && (!active.sector || c.dataset.sector === active.sector)
        && (!active.qual || (" " + (c.dataset.qual || "") + " ").includes(" " + active.qual + " "));
      c.hidden = !ok;
      if (ok) shown += 1;
    });
    if (empty) empty.hidden = shown > 0;
    document.querySelectorAll("[data-rec-filter]").forEach((b) => {
      const el = /** @type {HTMLElement} */ (b);
      el.setAttribute("aria-pressed", String(active[el.dataset.recFilter || ""] === (el.dataset.value || "")));
    });
  }
  document.querySelectorAll("[data-rec-filter]").forEach((b) => {
    b.addEventListener("click", () => {
      const el = /** @type {HTMLElement} */ (b);
      active[el.dataset.recFilter || ""] = el.dataset.value || "";
      apply();
    });
  });
  apply();

  /* ---- update feed: admit cards / answer keys / results -------------- */
  document.querySelectorAll("[data-upd-feed]").forEach((feed) => {
    const chips = feed.querySelectorAll("[data-upd-filter]");
    chips.forEach((c) => {
      c.addEventListener("click", () => {
        const want = (/** @type {HTMLElement} */ (c).dataset.updFilter || "").split(" ").filter(Boolean);
        feed.querySelectorAll("[data-upd-type]").forEach((li) => {
          const el = /** @type {HTMLElement} */ (li);
          el.hidden = want.length > 0 && !want.includes(el.dataset.updType || "");
        });
        chips.forEach((o) => o.setAttribute("aria-pressed", String(o === c)));
      });
    });
  });
})();
