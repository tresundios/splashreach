/* Splash Reach — interactions & motion
   Works without GSAP (falls back to IntersectionObserver); honours prefers-reduced-motion. */
(function () {
  "use strict";
  var doc = document.documentElement;
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var fine = window.matchMedia("(hover: hover) and (pointer: fine)").matches;
  var hasGsap = typeof window.gsap !== "undefined" && typeof window.ScrollTrigger !== "undefined";
  var BRAND = ["#08BBD5", "#FF5638", "#F52F67", "#753DE6", "#FFB52E"];
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  /* ---------- loader + page transitions ---------- */
  var wipe = $(".wipe");
  function reveal() {
    if (!wipe) return;
    if (doc.classList.contains("is-loading")) {
      wipe.classList.add("out");
      setTimeout(function () { doc.classList.remove("is-loading"); wipe.classList.remove("out"); }, reduce ? 0 : 950);
    }
  }
  if (document.readyState === "complete") setTimeout(reveal, 250);
  else window.addEventListener("load", function () { setTimeout(reveal, reduce ? 0 : 350); });
  setTimeout(reveal, 3500); // never trap the visitor behind the loader
  window.addEventListener("pageshow", function (e) { if (e.persisted) doc.classList.remove("is-leaving"); });

  document.addEventListener("click", function (e) {
    var a = e.target.closest("a");
    if (!a || reduce || a.closest("#wpadminbar")) return;
    var href = a.getAttribute("href");
    if (!href || href.charAt(0) === "#" || a.target === "_blank" || a.hasAttribute("download") ||
        e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || /^(mailto|tel|whatsapp|javascript):/i.test(href)) return;
    var url; try { url = new URL(a.href, location.href); } catch (err) { return; }
    if (url.origin !== location.origin || /\/wp-(admin|login)/.test(url.pathname)) return;
    if (url.pathname === location.pathname && url.search === location.search) return; // same page (hash jumps)
    e.preventDefault();
    try { sessionStorage.setItem("sr-trans", "1"); } catch (err) {}
    doc.classList.add("is-leaving");
    setTimeout(function () { window.location.href = url.href; }, 620);
  });

  /* mark current page in the nav (WordPress + static) */
  (function () {
    var here = location.pathname.replace(/index\.html$/, "");
    $$(".sr-nav .nav-link, .sr-nav .dropdown-item").forEach(function (l) {
      try {
        var u = new URL(l.href, location.href);
        if (!u.hash && u.pathname.replace(/index\.html$/, "") === here) {
          l.classList.add("active");
          var dd = l.closest(".dropdown"); if (dd) dd.querySelector(".nav-link").classList.add("active");
        }
      } catch (err) {}
    });
  })();

  /* ---------- nav ---------- */
  var nav = $(".sr-nav"), bar = $(".scroll-progress"), lastY = 0;
  function onScroll() {
    var y = window.scrollY;
    if (nav) {
      nav.classList.toggle("scrolled", y > 30);
      var open = $(".navbar-collapse.show");
      nav.classList.toggle("hide", y > 400 && y > lastY && !open);
    }
    if (bar) {
      var h = document.documentElement.scrollHeight - window.innerHeight;
      bar.style.transform = "scaleX(" + (h > 0 ? y / h : 0) + ")";
    }
    lastY = y;
  }
  window.addEventListener("scroll", onScroll, { passive: true }); onScroll();

  /* ---------- cursor ---------- */
  if (fine && !reduce) {
    var dot = $(".cursor-dot"), ring = $(".cursor-ring");
    if (dot && ring) {
      document.body.classList.add("has-cursor");
      var mx = -100, my = -100, rx = -100, ry = -100;
      window.addEventListener("mousemove", function (e) { mx = e.clientX; my = e.clientY; dot.style.transform = "translate(" + mx + "px," + my + "px)"; });
      (function loop() { rx += (mx - rx) * .18; ry += (my - ry) * .18; ring.style.transform = "translate(" + rx + "px," + ry + "px)"; requestAnimationFrame(loop); })();
      document.addEventListener("mouseover", function (e) { ring.classList.toggle("hover", !!e.target.closest("a,button,.opt,[data-cursor]")); });
      document.addEventListener("mouseleave", function () { mx = my = -100; });
    }
  }

  /* ---------- fill-from-pointer on buttons & cards ---------- */
  $$(".btn-splash,.btn-ghost,.svc-card").forEach(function (el) {
    el.addEventListener("pointerenter", function (e) {
      var r = el.getBoundingClientRect();
      el.style.setProperty("--mx", (e.clientX - r.left) + "px");
      el.style.setProperty("--my", (e.clientY - r.top) + "px");
    });
  });

  /* ---------- click droplets ---------- */
  if (!reduce && Element.prototype.animate) {
    document.addEventListener("click", function (e) {
      if (!e.target.closest(".btn-splash,.btn-ghost,.seg button,.opt,.chips button,[data-splash]")) return;
      for (var i = 0; i < 10; i++) {
        var d = document.createElement("i");
        d.className = "droplet";
        var s = 5 + Math.random() * 9;
        d.style.cssText = "left:" + e.clientX + "px;top:" + e.clientY + "px;width:" + s + "px;height:" + s + "px;background:" + BRAND[i % 5];
        document.body.appendChild(d);
        var ang = Math.random() * Math.PI * 2, dist = 40 + Math.random() * 70;
        d.animate([
          { transform: "translate(0,0) scale(1)", opacity: 1 },
          { transform: "translate(" + Math.cos(ang) * dist + "px," + (Math.sin(ang) * dist + 30) + "px) scale(0)", opacity: 0 }
        ], { duration: 700 + Math.random() * 300, easing: "cubic-bezier(.22,1,.36,1)" }).onfinish = (function (n) { return function () { n.remove(); }; })(d);
      }
    });
  }

  /* ---------- magnetic + tilt ---------- */
  if (fine && !reduce) {
    $$("[data-magnetic]").forEach(function (el) {
      el.addEventListener("mousemove", function (e) {
        var r = el.getBoundingClientRect();
        el.style.transform = "translate(" + (e.clientX - r.left - r.width / 2) * .25 + "px," + (e.clientY - r.top - r.height / 2) * .35 + "px)";
      });
      el.addEventListener("mouseleave", function () { el.style.transform = ""; });
    });
    $$("[data-tilt]").forEach(function (el) {
      el.addEventListener("mousemove", function (e) {
        var r = el.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
        el.style.transform = "perspective(900px) rotateX(" + (-y * 6) + "deg) rotateY(" + (x * 8) + "deg) translateY(-6px)";
      });
      el.addEventListener("mouseleave", function () { el.style.transform = ""; });
    });
  }

  /* ---------- word rotator ---------- */
  $$(".rotator").forEach(function (r) {
    var items = $$("span", r), i = 0;
    if (!items.length) return;
    items[0].classList.add("on");
    if (reduce) return;
    setInterval(function () {
      var cur = items[i]; i = (i + 1) % items.length; var nxt = items[i];
      cur.classList.remove("on"); cur.classList.add("off");
      nxt.classList.remove("off"); void nxt.offsetWidth; nxt.classList.add("on");
      setTimeout(function () { cur.classList.remove("off"); }, 750);
    }, 2400);
  });

  /* ---------- hero megaphone: broadcast ripples + paint drops ---------- */
  var art = $(".hero-art svg");
  if (art && !reduce && Element.prototype.animate) {
    var g = art.querySelector(".fx"), w3 = art.querySelector(".w3");
    var NS = "http://www.w3.org/2000/svg";
    function ripple() {
      if (document.hidden) return;
      var p = document.createElementNS(NS, "path");
      p.setAttribute("d", w3.getAttribute("d")); p.setAttribute("class", "ripple"); p.setAttribute("stroke-width", "3");
      p.style.stroke = BRAND[Math.floor(Math.random() * 2) === 0 ? 0 : 3];
      g.appendChild(p);
      p.animate([{ transform: "scale(.55)", opacity: 0 }, { transform: "scale(.9)", opacity: .7, offset: .2 }, { transform: "scale(1.9)", opacity: 0 }],
        { duration: 3200, easing: "cubic-bezier(.22,1,.36,1)" }).onfinish = function () { p.remove(); };
    }
    function drop() {
      if (document.hidden) return;
      var c = document.createElementNS(NS, "circle"), r = 2 + Math.random() * 4.5;
      c.setAttribute("cx", "122"); c.setAttribute("cy", 96 + Math.random() * 26); c.setAttribute("r", r);
      c.setAttribute("fill", BRAND[1 + Math.floor(Math.random() * 4)]);
      g.appendChild(c);
      var ang = (-40 + Math.random() * 80) * Math.PI / 180, dist = 50 + Math.random() * 90;
      c.animate([{ transform: "translate(0,0) scale(.2)", opacity: 0 }, { opacity: 1, offset: .15 },
        { transform: "translate(" + Math.cos(ang) * dist + "px," + (Math.sin(ang) * dist + 18) + "px) scale(1)", opacity: 0 }],
        { duration: 1600 + Math.random() * 900, easing: "cubic-bezier(.16,1,.3,1)" }).onfinish = function () { c.remove(); };
    }
    setInterval(ripple, 1100); ripple();
    setInterval(drop, 260);
    $$(".wave", art).forEach(function (w, i) {
      w.animate([{ opacity: 1 }, { opacity: .35 }, { opacity: 1 }], { duration: 1600, delay: i * 180, iterations: Infinity, easing: "ease-in-out" });
    });
    // parallax follow
    if (fine) {
      var hero = $(".hero");
      hero.addEventListener("mousemove", function (e) {
        var r = hero.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
        art.style.transform = "translate(" + x * 18 + "px," + y * 18 + "px) rotate(" + x * 4 + "deg)";
        $$(".chip-float").forEach(function (c, i) { c.style.translate = (x * (14 + i * 10)) + "px " + (y * (14 + i * 8)) + "px"; });
      });
    }
  }

  /* ---------- segmented controls ---------- */
  window.srSeg = function (seg) {
    var pill = $(".pill", seg), on = $("button.on", seg);
    if (pill && on) { pill.style.left = on.offsetLeft + "px"; pill.style.width = on.offsetWidth + "px"; }
  };
  $$(".seg").forEach(function (seg) {
    if (!$(".pill", seg)) { var p = document.createElement("span"); p.className = "pill"; seg.prepend(p); }
    $$("button", seg).forEach(function (b) {
      b.addEventListener("click", function () {
        $$("button", seg).forEach(function (x) { x.classList.remove("on"); }); b.classList.add("on"); window.srSeg(seg);
        seg.dispatchEvent(new CustomEvent("seg", { detail: b.dataset.v }));
      });
    });
    window.srSeg(seg); window.addEventListener("resize", function () { window.srSeg(seg); });
    if (document.fonts) document.fonts.ready.then(function () { window.srSeg(seg); });
  });

  /* ---------- filter chips ---------- */
  $$("[data-filter-group]").forEach(function (grp) {
    var target = $(grp.dataset.filterGroup);
    $$("button", grp).forEach(function (b) {
      b.addEventListener("click", function () {
        $$("button", grp).forEach(function (x) { x.classList.remove("on"); }); b.classList.add("on");
        var f = b.dataset.f;
        $$(".filter-item", target).forEach(function (it) {
          var show = f === "all" || (it.dataset.tags || "").split(" ").indexOf(f) > -1;
          it.classList.toggle("hidden", !show);
          if (show && it.animate && !reduce) it.animate([{ opacity: 0, transform: "translateY(16px)" }, { opacity: 1, transform: "none" }], { duration: 500, easing: "cubic-bezier(.22,1,.36,1)" });
        });
        if (hasGsap) ScrollTrigger.refresh();
      });
    });
  });

  /* ---------- contact form -> WhatsApp ---------- */
  var form = $("#enquiry");
  if (form) form.addEventListener("submit", function (e) {
    e.preventDefault();
    var f = new FormData(form), lines = ["Hi Splash Reach! New enquiry from the website:"];
    f.forEach(function (v, k) { if (v) lines.push(k + ": " + v); });
    window.open("https://wa.me/919840855590?text=" + encodeURIComponent(lines.join("\n")), "_blank", "noopener");
    $("#enquiry-ok").classList.remove("d-none");
  });
  $$(".year").forEach(function (y) { y.textContent = new Date().getFullYear(); });

  /* ---------- split text ---------- */
  function split(el) {
    if (el.dataset.splitDone) return;
    el.dataset.splitDone = 1;
    var walk = function (node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (n) {
        if (n.nodeType === 3) {
          var frag = document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(function (w) {
            if (!w) return;
            if (/^\s+$/.test(w)) { frag.appendChild(document.createTextNode(" ")); return; }
            var o = document.createElement("span"); o.className = "split-line";
            var i = document.createElement("span"); i.textContent = w; o.appendChild(i); frag.appendChild(o);
          });
          n.parentNode.replaceChild(frag, n);
        } else if (n.nodeType === 1 && n.tagName !== "BR") {
          if (n.classList.contains("rotator")) return;
          if (n.children.length === 0 && n.textContent.indexOf(" ") === -1) {
            var o = document.createElement("span"); o.className = "split-line";
            n.parentNode.insertBefore(o, n); var i = document.createElement("span"); i.appendChild(n); o.appendChild(i);
          } else walk(n);
        }
      });
    };
    walk(el);
  }

  /* ---------- motion ---------- */
  if (reduce) { $$("[data-reveal],[data-split]").forEach(function (el) { el.classList.add("revealed"); }); return; }

  if (!hasGsap) {
    var io = new IntersectionObserver(function (ents) {
      ents.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("revealed"); en.target.style.transition = "opacity .9s, transform .9s"; io.unobserve(en.target); } });
    }, { threshold: .12 });
    $$("[data-reveal]").forEach(function (el) { io.observe(el); });
    $$("[data-split]").forEach(function (el) { el.classList.add("revealed"); });
    $$("[data-count]").forEach(function (el) { el.textContent = el.dataset.count; });
    return;
  }

  gsap.registerPlugin(ScrollTrigger);
  gsap.defaults({ ease: "expo.out", duration: 1.2 });

  // headline splits
  $$("[data-split]").forEach(function (el) {
    split(el);
    var words = $$(".split-line > span", el);
    el.classList.add("revealed");
    var hero = el.closest(".hero,.page-hero");
    gsap.from(words, {
      yPercent: 115, rotate: 4, duration: 1.3, stagger: .055, delay: hero ? (doc.classList.contains("is-loading") ? 1.0 : .35) : 0,
      scrollTrigger: hero ? null : { trigger: el, start: "top 85%" }
    });
  });

  // reveals
  $$("[data-reveal]").forEach(function (el) {
    var type = el.dataset.reveal || "up";
    var inHero = el.closest(".hero,.page-hero");
    var base = { opacity: 0, duration: 1.2 };
    if (type === "up") base.y = 50;
    if (type === "left") base.x = -60;
    if (type === "right") base.x = 60;
    if (type === "scale") { base.scale = .85; base.y = 30; }
    if (type === "clip") { base.clipPath = "inset(0 0 100% 0 round 28px)"; base.y = 30; }
    el.classList.add("revealed");
    if (type === "stagger") {
      gsap.set(el, { opacity: 1 });
      gsap.from(el.children, { opacity: 0, y: 50, stagger: .09, duration: 1.1, scrollTrigger: { trigger: el, start: "top 85%" } });
      return;
    }
    gsap.from(el, Object.assign(base, inHero ? { delay: (doc.classList.contains("is-loading") ? 1.2 : .55) + (+el.dataset.delay || 0) }
      : { delay: +el.dataset.delay || 0, scrollTrigger: { trigger: el, start: "top 88%" } }));
  });

  // counters
  $$("[data-count]").forEach(function (el) {
    var end = +el.dataset.count, o = { v: 0 };
    gsap.to(o, { v: end, duration: 2.2, ease: "power3.out", scrollTrigger: { trigger: el, start: "top 90%" },
      onUpdate: function () { el.textContent = "plain" in el.dataset ? Math.round(o.v) : Math.round(o.v).toLocaleString("en-IN"); } });
  });

  // parallax
  $$("[data-speed]").forEach(function (el) {
    gsap.to(el, { yPercent: -20 * (+el.dataset.speed), rotate: (+el.dataset.rot || 0), ease: "none",
      scrollTrigger: { trigger: el.closest("section") || el, start: "top bottom", end: "bottom top", scrub: true } });
  });

  // process line
  $$(".process").forEach(function (p) {
    var line = $(".process-line i", p);
    if (line) gsap.to(line, { scaleY: 1, ease: "none", scrollTrigger: { trigger: p, start: "top 70%", end: "bottom 70%", scrub: true } });
    $$(".step", p).forEach(function (s) {
      ScrollTrigger.create({ trigger: s, start: "top 70%", onEnter: function () { s.classList.add("lit"); }, onLeaveBack: function () { s.classList.remove("lit"); } });
    });
  });

  // why bars
  $$(".why").forEach(function (w) { ScrollTrigger.create({ trigger: w, start: "top 85%", onEnter: function () { w.classList.add("in"); } }); });

  // horizontal audience scroll (desktop)
  var mm = gsap.matchMedia();
  mm.add("(min-width: 992px)", function () {
    $$(".aud-wrap").forEach(function (wrap) {
      var track = $(".aud-track", wrap);
      var dist = function () { return track.scrollWidth - window.innerWidth; };
      gsap.to(track, { x: function () { return -dist(); }, ease: "none",
        scrollTrigger: { trigger: wrap, start: "top top", end: function () { return "+=" + dist(); }, pin: true, scrub: 1, invalidateOnRefresh: true } });
    });
  });

  // marquee speed-up on scroll velocity
  var tracks = $$(".marquee-track");
  if (tracks.length) ScrollTrigger.create({ onUpdate: function (self) {
    var v = Math.min(Math.abs(self.getVelocity()) / 1500, 3);
    tracks.forEach(function (t) { t.getAnimations().forEach(function (a) { a.playbackRate = 1 + v; }); });
  } });

  // big footer text
  var giant = $(".footer-giant");
  if (giant) gsap.from(giant, { xPercent: -12, opacity: .2, ease: "none", scrollTrigger: { trigger: giant, start: "top bottom", end: "bottom 80%", scrub: true } });

  window.addEventListener("load", function () { ScrollTrigger.refresh(); });
})();
