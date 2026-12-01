/* Perilaku halaman: bahasa, menu aktif, filter sertifikat, pop-up foto. */
(function () {
  var root = document.documentElement;
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  /* ---------- 1. Bahasa ID / EN ---------- */
  function setLang(l) {
    root.lang = l;
    $$("[data-setlang]").forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.setlang === l ? "true" : "false"); });
    try { localStorage.setItem("lang", l); } catch (e) {}
  }
  $$("[data-setlang]").forEach(function (b) { b.addEventListener("click", function () { setLang(b.dataset.setlang); }); });
  setLang(root.lang === "en" ? "en" : "id");

  /* ---------- 2. Menu aktif (sidebar dan menu atas) ---------- */
  var links = {}, topMenu = $(".topbar .menu"), raf = 0, pending = "";
  $$(".menu a").forEach(function (a) { var k = a.getAttribute("href").slice(1); (links[k] = links[k] || []).push(a); });

  function centerActiveTab() {                       // geser menu atas langsung, tanpa animasi (ringan di HP)
    var a = $("a.on", topMenu);
    if (!a || !topMenu.offsetParent) return;
    var m = topMenu.getBoundingClientRect(), r = a.getBoundingClientRect();
    topMenu.scrollLeft += r.left - m.left - (m.width - r.width) / 2;
  }
  function applyActive() {
    raf = 0;
    Object.keys(links).forEach(function (k) { links[k].forEach(function (a) { a.classList.toggle("on", k === pending); }); });
    centerActiveTab();
  }
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting && links[e.target.id]) { pending = e.target.id; if (!raf) raf = requestAnimationFrame(applyActive); }
      });
    }, { rootMargin: "-35% 0px -60% 0px" });
    $$("main section").forEach(function (s) { io.observe(s); });
  }

  /* ---------- 3. Filter sertifikat ---------- */
  var chips = $$(".chip"), items = $$(".cgrid li");
  chips.forEach(function (c) {
    c.addEventListener("click", function () {
      chips.forEach(function (x) { x.classList.toggle("on", x === c); });
      items.forEach(function (li) { li.hidden = c.dataset.f !== "all" && li.dataset.g !== c.dataset.f; });
    });
  });

  /* ---------- 4. Pop-up foto galeri dan sertifikat ---------- */
  var lb = $(".lb"), img = $("img", lb), pdf = $(".lb-cap a", lb);
  $$(".g, .cert").forEach(function (el) {
    el.addEventListener("click", function () {
      img.src = el.dataset.src;
      img.alt = (root.lang === "en" ? el.dataset.capen : el.dataset.cap) || "";
      if (el.dataset.pdf) { pdf.href = el.dataset.pdf; pdf.hidden = false; } else { pdf.hidden = true; }
      if (lb.showModal) lb.showModal(); else window.open(el.dataset.pdf || el.dataset.src);
    });
  });
  $(".lb-x", lb).addEventListener("click", function () { lb.close(); });
  lb.addEventListener("click", function (e) { if (e.target === lb) lb.close(); });
})();
