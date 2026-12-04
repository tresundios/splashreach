/* Splash Reach — bundle builder. Data comes from window.SR_DATA (generated from data.py). */
(function () {
  "use strict";
  var D = window.SR_DATA; if (!D) return;
  var root = document.getElementById("builder"); if (!root) return;
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function inr(n) { return "₹" + Math.round(n).toLocaleString("en-IN"); }
  function nice(x) { return Math.round(x / 100) * 100 - 1; }

  var state = { starter: true, items: { seo: 1, smm: 1 } };

  // tween a number in an element
  function tween(el, to) {
    var from = +(el.dataset.v || 0); el.dataset.v = to;
    if (reduce || from === to) { el.textContent = inr(to); return; }
    var t0 = performance.now(), dur = 650;
    (function step(t) {
      var k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 4);
      el.textContent = inr(from + (to - from) * e);
      if (k < 1) requestAnimationFrame(step);
    })(t0);
  }

  function render() {
    // option UI
    $$(".opt", root).forEach(function (o) {
      var k = o.dataset.k;
      var on = k === "starter" ? state.starter : state.items.hasOwnProperty(k);
      o.classList.toggle("on", on); o.setAttribute("aria-checked", on);
      $$(".tiers button", o).forEach(function (b) { b.classList.toggle("on", on && +b.dataset.t === state.items[k]); });
    });
    var keys = Object.keys(state.items), list = 0, lines = [];
    D.services.forEach(function (s) {
      if (!state.items.hasOwnProperty(s.key)) return;
      var t = state.items[s.key], p = s.tiers[t][0]; list += p;
      lines.push('<div class="sum-line"><span><i class="bi ' + s.icon + ' me-2" style="color:' + s.color + '"></i>' + s.name + " · " + D.tierNames[t] + "</span><span>" + inr(p) + "/mo</span></div>");
    });
    var rate = D.discount[keys.length] || 0;
    var monthly = keys.length ? (rate ? nice(list * (1 - rate)) : list) : 0;
    var oneTime = state.starter ? (keys.length ? D.starter.bundled : D.starter.price) : 0;
    if (state.starter) lines.unshift('<div class="sum-line"><span><i class="bi bi-window-stack me-2" style="color:#FFB52E"></i>Splash Starter (one-time)</span><span>' +
      (keys.length ? '<s class="opacity-50 me-1">' + inr(D.starter.price) + "</s>" : "") + inr(oneTime) + "</span></div>");
    $("#sum-lines").innerHTML = lines.join("") || '<p class="text-white-50 small mb-0">Pick at least one service to see your price.</p>';
    tween($("#sum-monthly"), monthly);
    tween($("#sum-onetime"), oneTime);
    tween($("#sum-3m"), monthly * 3 + oneTime);
    var save = (list - monthly) * 3 + (state.starter && keys.length ? D.starter.price - D.starter.bundled : 0);
    var badge = $("#sum-save");
    badge.textContent = save > 0 ? "You save " + inr(save) + " over 3 months" + (rate ? " · " + Math.round(rate * 100) + "% bundle discount" : "") : "Add a second service to unlock 10% off";
    // whatsapp link
    var msg = ["Hi Splash Reach, I'd like this bundle:"];
    if (state.starter) msg.push("- Splash Starter (website + business email)");
    D.services.forEach(function (s) { if (state.items.hasOwnProperty(s.key)) msg.push("- " + s.name + " " + D.tierNames[state.items[s.key]]); });
    msg.push("Estimate: " + inr(monthly) + "/mo + " + inr(oneTime) + " one-time (excl. GST)");
    $("#sum-wa").href = "https://wa.me/919840855590?text=" + encodeURIComponent(msg.join("\n"));
  }

  root.addEventListener("click", function (e) {
    var tierBtn = e.target.closest(".tiers button");
    var opt = e.target.closest(".opt"); if (!opt) return;
    var k = opt.dataset.k;
    if (k === "starter") { state.starter = !state.starter; render(); return; }
    if (tierBtn) { state.items[k] = +tierBtn.dataset.t; }
    else if (state.items.hasOwnProperty(k)) { delete state.items[k]; }
    else { state.items[k] = 1; }
    render();
  });
  root.addEventListener("keydown", function (e) {
    if ((e.key === "Enter" || e.key === " ") && e.target.classList.contains("opt")) { e.preventDefault(); e.target.click(); }
  });

  // preset buttons elsewhere on the page load into the builder
  $$("[data-load]").forEach(function (b) {
    b.addEventListener("click", function () {
      var p = JSON.parse(b.dataset.load);
      state.items = p.items; state.starter = !!p.starter; render();
      root.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "start" });
    });
  });

  // tier switch for the per-service tier grid
  var seg = document.getElementById("tier-seg");
  if (seg) seg.addEventListener("seg", function (e) {
    $$("[data-svc-panel]").forEach(function (p) {
      var show = p.dataset.svcPanel === e.detail;
      p.classList.toggle("d-none", !show);
      if (show && p.animate && !reduce) $$(".tier", p).forEach(function (t, i) {
        t.animate([{ opacity: 0, transform: "translateY(24px)" }, { opacity: 1, transform: "none" }], { duration: 600, delay: i * 70, easing: "cubic-bezier(.22,1,.36,1)", fill: "backwards" });
      });
    });
  });

  render();
})();
