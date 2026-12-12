/* Pilotory /work pages: filters, mobile bar, and the same first-touch + counter script as the home page.
   No name, email or phone is read or stored. Uses only the CRM's existing "visit" and "booking_click" counters. */
(() => {
  const CRM = "https://iaxgayagjqbtnsgmzguz.supabase.co/functions/v1/site-lead";
  const KEY = "pilotory_ft", UTM = ["utm_source", "utm_medium", "utm_campaign", "utm_content", "utm_term"];
  const store = (k, v) => { try { localStorage.setItem(k, v); } catch (e) {} };
  const load = k => { try { return localStorage.getItem(k); } catch (e) { return null; } };
  const qs = new URLSearchParams(location.search);

  /* first touch: same format and rules as the home page, so a lead who lands here from WhatsApp keeps its UTM tags */
  let ft = null;
  try { ft = JSON.parse(load(KEY) || "null"); } catch (e) {}
  if (!ft || !/^PX-[A-Z0-9]{8,20}$/.test(ft.ref || "") || Date.now() - (ft.t || 0) > 90 * 864e5) {
    let host = "";
    try { host = document.referrer ? new URL(document.referrer).hostname.replace(/^www\./, "") : ""; } catch (e) {}
    if (host === location.hostname.replace(/^www\./, "")) host = "";
    const abc = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789", rnd = new Uint8Array(12);
    (window.crypto || window.msCrypto).getRandomValues(rnd);
    ft = { ref: "PX-" + [...rnd].map(n => abc[n % abc.length]).join(""), t: Date.now(), first_seen_at: new Date().toISOString(), referrer: host,
      landing_anchor: "", landing_path: location.pathname.slice(0, 120), fbclid: (qs.get("fbclid") || "").slice(0, 200) };
    UTM.forEach(k => { if (qs.get(k)) ft[k] = qs.get(k).slice(0, 200); });
    store(KEY, JSON.stringify(ft));
  }
  const quiet = navigator.doNotTrack === "1" || window.doNotTrack === "1";
  const sent = {};
  function event(name) {
    if (quiet || sent[name]) return; sent[name] = 1;
    if (name === "visit") { const d = new Date().toISOString().slice(0, 10); if (load("pilotory_seen") === d) return; store("pilotory_seen", d); }
    const tracking = { referrer: ft.referrer, landing_anchor: ft.landing_anchor, landing_path: ft.landing_path, fbclid: ft.fbclid, first_seen_at: ft.first_seen_at, device: matchMedia("(max-width: 760px)").matches ? "mobile" : "desktop" };
    UTM.forEach(k => { if (ft[k]) tracking[k] = ft[k]; });
    try { fetch(CRM, { method: "POST", headers: { "Content-Type": "text/plain;charset=UTF-8" }, body: JSON.stringify({ type: "event", name, ref: ft.ref, tracking }), keepalive: true, credentials: "omit" }).catch(() => {}); } catch (e) {}
  }
  event("visit");
  document.addEventListener("click", e => { if (e.target.closest('a[href*="#book"]')) event("booking_click"); });

  /* filters: ?type=ai|saas|mobile|business and ?market=in|ae|us|global. Chips are plain links, so a shared link opens filtered. */
  const grid = document.querySelector("[data-filterable]");
  if (grid) {
    const type = qs.get("type") || "", market = qs.get("market") || "";
    document.querySelectorAll(".chip[data-type]").forEach(c => c.setAttribute("aria-current", String(c.dataset.type === type)));
    document.querySelectorAll(".chip[data-market]").forEach(c => c.setAttribute("aria-current", String(c.dataset.market === market)));
    document.querySelectorAll(".chip").forEach(c => {   // keep the other filter and any tracking tags when a chip is clicked
      const u = new URL(c.href, location.href), p = new URLSearchParams(location.search);
      if (c.dataset.type !== undefined) { c.dataset.type ? p.set("type", c.dataset.type) : p.delete("type"); }
      if (c.dataset.market !== undefined) { c.dataset.market ? p.set("market", c.dataset.market) : p.delete("market"); }
      u.search = p.toString(); c.href = u.pathname + (u.search || "");
    });
    const bar = document.querySelector(".filters .wrap"), on = bar && bar.querySelector('.chip[aria-current="true"][data-type]:not([data-type=""])');
    if (bar && on && bar.scrollWidth > bar.clientWidth) bar.scrollLeft = on.offsetLeft - 20;   // phones: bring the chosen chip into view
    let shown = 0;
    document.querySelectorAll(".card[data-types]").forEach(card => {
      const ok = (!type || card.dataset.types.split(" ").includes(type)) && (!market || card.dataset.markets.split(" ").includes(market));
      card.hidden = !ok; if (ok) shown++;
    });
    document.querySelectorAll(".w-group").forEach(g => { g.hidden = !g.querySelector(".card[data-types]:not([hidden])"); });
    const empty = document.querySelector(".empty"); if (empty) empty.classList.toggle("show", shown === 0);
    if (type || market) {   // a filtered link (for example /work/?type=mobile) goes straight to the matching projects
      document.body.classList.add("filtered");
      const label = [type && (document.querySelector(`.chip[data-type="${type}"]`) || {}).textContent, market && (document.querySelector(`.chip[data-market="${market}"]`) || {}).textContent].filter(Boolean).join(", ");
      const cnt = document.querySelector(".w-count"); if (cnt && shown) { cnt.textContent = `Showing ${shown} ${shown === 1 ? "project" : "projects"}: ${label}.`; cnt.hidden = false; }
    }
  }

  /* client wall: names only, filtered by industry and market (buttons, so the project filters above are untouched) */
  const wall = document.querySelector(".wall");
  if (wall) {
    let ind = "", mk = "";
    const empty = document.querySelector(".wall-empty");
    const apply = () => {
      let n = 0;
      wall.querySelectorAll("li").forEach(li => { const ok = (!ind || li.dataset.ind === ind) && (!mk || li.dataset.mk === mk); li.hidden = !ok; if (ok) n++; });
      document.querySelectorAll(".wall-filters .chip[data-ind]").forEach(c => c.setAttribute("aria-pressed", String(c.dataset.ind === ind)));
      document.querySelectorAll(".wall-filters .chip[data-mk]").forEach(c => c.setAttribute("aria-pressed", String(c.dataset.mk === mk)));
      if (empty) empty.hidden = n > 0;
    };
    document.querySelectorAll(".wall-filters .chip").forEach(c => c.addEventListener("click", () => { if (c.dataset.ind !== undefined) ind = c.dataset.ind; else mk = c.dataset.mk; apply(); }));
    const reset = document.querySelector(".wall-reset"); if (reset) reset.addEventListener("click", () => { ind = ""; mk = ""; apply(); });
  }

  /* sticky mobile booking bar, as on the home page */
  const mbar = document.getElementById("mbar"), cta = document.querySelector(".w-cta");
  if (mbar) {
    const on = () => { const h = document.documentElement, p = h.scrollTop / Math.max(1, h.scrollHeight - h.clientHeight); const nearCta = cta && cta.getBoundingClientRect().top < innerHeight; mbar.classList.toggle("show", p > 0.08 && !nearCta); };
    addEventListener("scroll", on, { passive: true }); on();
  }
})();
