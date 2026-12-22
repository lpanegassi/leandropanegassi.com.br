/* Banner de cookies (LGPD) + Consent Mode v2 + eventos no dataLayer (GTM).
   O consentimento padrão (tudo negado) é definido no <head> de cada página, antes do GTM. */
(function () {
  var KEY = "lp-consent";
  function gtag() { window.dataLayer = window.dataLayer || []; window.dataLayer.push(arguments); }
  function get() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function set(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }

  var css = "#lp-cc{position:fixed;left:16px;right:16px;bottom:16px;z-index:9999;max-width:560px;margin:0 auto;" +
    "background:#0E1116;color:#F3F0E8;border:1px solid #2A2F38;padding:18px 20px;font:15px/1.5 Inter,system-ui,sans-serif;" +
    "box-shadow:0 12px 32px rgba(0,0,0,.35)}#lp-cc p{margin:0 0 14px}#lp-cc a{color:#19C37D}" +
    "#lp-cc .b{display:flex;gap:10px;flex-wrap:wrap}#lp-cc button{font:600 14px Inter,system-ui,sans-serif;padding:9px 18px;" +
    "cursor:pointer;border:2px solid #19C37D}#lp-cc .y{background:#19C37D;color:#0E1116}#lp-cc .n{background:transparent;color:#F3F0E8}" +
    "#lp-cc button:focus-visible{outline:2px solid #F3F0E8;outline-offset:2px}";

  function close(box) { if (box && box.parentNode) box.parentNode.removeChild(box); }

  function choose(v, box) {
    set(v);
    gtag("consent", "update", { analytics_storage: v === "granted" ? "granted" : "denied" });
    close(box);
  }

  function show() {
    if (document.getElementById("lp-cc")) return;
    if (!document.getElementById("lp-cc-css")) {
      var st = document.createElement("style"); st.id = "lp-cc-css"; st.textContent = css;
      document.head.appendChild(st);
    }
    var box = document.createElement("div");
    box.id = "lp-cc"; box.setAttribute("role", "dialog"); box.setAttribute("aria-label", "Preferências de cookies");
    box.innerHTML = "<p>Uso cookies do Google Analytics só para entender quais conteúdos são lidos. " +
      "Nada de anúncios nem venda de dados. Você aceita?</p>" +
      '<div class="b"><button type="button" class="y">Aceitar</button><button type="button" class="n">Recusar</button></div>';
    box.querySelector(".y").onclick = function () { choose("granted", box); };
    box.querySelector(".n").onclick = function () { choose("denied", box); };
    document.body.appendChild(box);
  }

  window.lpCookies = show; // reabre o banner (link "Preferências de cookies" no rodapé)

  function start() {
    if (!get()) show();
    // Eventos para o GTM (dataLayer). Downloads de PDF e cliques externos vêm da medição otimizada do GA4.
    document.addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest("a[href]");
      if (!a) return;
      var h = a.getAttribute("href");
      if (a.hasAttribute("data-lp-cookies")) { e.preventDefault(); show(); return; }
      var ev = null;
      if (/^mailto:/i.test(h)) ev = { event: "generate_lead", lead_method: "email" };
      else if (/chat\.whatsapp\.com/i.test(h)) ev = { event: "join_group", group_id: "comunidade_whatsapp" };
      else if (/wa\.me|whatsapp\.com/i.test(h)) ev = { event: "generate_lead", lead_method: "whatsapp" };
      else if (/linkedin\.com/i.test(h)) ev = { event: "linkedin_click" };
      if (ev) { ev.link_url = a.href; window.dataLayer = window.dataLayer || []; window.dataLayer.push(ev); }
    }, true);
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
})();
