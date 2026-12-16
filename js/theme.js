/* Dark is the default. Choice is remembered in localStorage. */
(function () {
  var KEY = "jyd-theme", root = document.documentElement, t = "dark";
  try { t = localStorage.getItem(KEY) || "dark"; } catch (e) {}
  root.setAttribute("data-theme", t);
  document.addEventListener("DOMContentLoaded", function () {
    var b = document.getElementById("theme-toggle");
    if (!b) return;
    function sync() {
      var d = root.getAttribute("data-theme") === "dark";
      b.setAttribute("aria-pressed", String(!d));
      b.setAttribute("aria-label", d ? "Switch to light mode" : "Switch to dark mode");
    }
    sync();
    b.addEventListener("click", function () {
      var n = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
      root.setAttribute("data-theme", n);
      try { localStorage.setItem(KEY, n); } catch (e) {}
      sync();
    });
  });
})();
