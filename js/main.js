document.addEventListener("DOMContentLoaded", function () {
  var C = window.SITE_CONFIG || {};
  // Contact links from config
  document.querySelectorAll("[data-cfg]").forEach(function (el) {
    var k = el.getAttribute("data-cfg");
    if (k === "email-link") el.href = "mailto:" + C.email + "?subject=" + encodeURIComponent(C.emailSubject || "");
    else if (k === "email-text") el.textContent = C.email;
    else if (k === "linkedin") el.href = C.linkedin;
    else if (k === "linkedin-text") el.textContent = C.linkedin.replace("https://www.", "");
    else if (k === "video") el.href = C.videoIntro;
  });
  document.querySelectorAll(".yr").forEach(function (e) { e.textContent = new Date().getFullYear(); });

  // Mobile menu
  var nb = document.getElementById("nav-toggle"), nl = document.getElementById("nav-links");
  if (nb && nl) {
    nb.addEventListener("click", function () {
      var o = nl.classList.toggle("open"); nb.setAttribute("aria-expanded", String(o));
    });
    nl.addEventListener("click", function (e) {
      if (e.target.tagName === "A") { nl.classList.remove("open"); nb.setAttribute("aria-expanded", "false"); }
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nl.classList.contains("open")) { nl.classList.remove("open"); nb.setAttribute("aria-expanded", "false"); nb.focus(); }
    });
  }

  // Scroll reveal (skipped for reduced motion)
  var rm = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var rv = document.querySelectorAll(".reveal");
  if (rm || !("IntersectionObserver" in window)) rv.forEach(function (e) { e.classList.add("in"); });
  else {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add("in"); io.unobserve(x.target); } });
    }, { threshold: 0.12 });
    rv.forEach(function (e) { io.observe(e); });
  }

  // Active nav link
  var links = document.querySelectorAll("#nav-links a[href^='#']");
  if (links.length && "IntersectionObserver" in window) {
    var map = {}; links.forEach(function (a) { map[a.getAttribute("href").slice(1)] = a; });
    var so = new IntersectionObserver(function (es) {
      es.forEach(function (x) {
        if (x.isIntersecting) { links.forEach(function (a) { a.removeAttribute("aria-current"); }); var a = map[x.target.id]; if (a) a.setAttribute("aria-current", "true"); }
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    Object.keys(map).forEach(function (id) { var s = document.getElementById(id); if (s) so.observe(s); });
  }

  // Lightbox gallery
  var dlg = document.getElementById("lightbox");
  var figs = Array.prototype.slice.call(document.querySelectorAll("[data-zoom]"));
  if (dlg && figs.length) {
    var img = dlg.querySelector("img"), cap = dlg.querySelector(".lb-cap"), idx = 0, opener = null;
    function show(i) {
      idx = (i + figs.length) % figs.length;
      var f = figs[idx]; img.src = f.getAttribute("data-zoom"); img.alt = f.getAttribute("data-alt");
      cap.textContent = f.getAttribute("data-caption") + "  (" + (idx + 1) + " / " + figs.length + ")";
    }
    figs.forEach(function (f, i) { f.addEventListener("click", function () { opener = f; show(i); dlg.showModal(); }); });
    dlg.querySelector(".lb-prev").addEventListener("click", function () { show(idx - 1); });
    dlg.querySelector(".lb-next").addEventListener("click", function () { show(idx + 1); });
    dlg.querySelector(".lb-close").addEventListener("click", function () { dlg.close(); });
    dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); });
    dlg.addEventListener("close", function () { if (opener) opener.focus(); });
    dlg.addEventListener("keydown", function (e) {
      if (e.key === "ArrowLeft") show(idx - 1); if (e.key === "ArrowRight") show(idx + 1);
    });
  }
});
