/* Fundo animado do hero: malha de pontos (o dado) com ligações que acendem em verde perto do cursor (o sinal).
   Canvas 2D, sem bibliotecas. Pausa fora da tela e com a aba oculta; fica estático com "reduzir movimento". */
(function () {
  var hero = document.querySelector(".hero");
  if (!hero || !window.requestAnimationFrame) return;
  var cv = document.createElement("canvas");
  cv.className = "hero-bg"; cv.setAttribute("aria-hidden", "true");
  hero.insertBefore(cv, hero.firstChild);
  var cx = cv.getContext("2d");
  if (!cx) return;

  var still = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var W = 0, H = 0, pts = [], pulses = [], mouse = { x: -9999, y: -9999, on: false }, raf = 0, visible = true, last = 0;
  var LINK = 150, REACH = 210, SINAL = "25,195,125", NEVOA = "169,176,188";

  function resize() {
    var r = hero.getBoundingClientRect(), d = Math.min(window.devicePixelRatio || 1, 2);
    W = r.width; H = r.height;
    cv.width = Math.round(W * d); cv.height = Math.round(H * d);
    cx.setTransform(d, 0, 0, d, 0, 0);
    var n = Math.max(28, Math.min(110, Math.round(W * H / 11000)));
    pts = [];
    for (var i = 0; i < n; i++) {
      pts.push({ x: Math.random() * W, y: Math.random() * H,
                 vx: (Math.random() - .5) * .28, vy: (Math.random() - .5) * .28,
                 r: 1 + Math.random() * 1.4 });
    }
    pulses = [];
    draw(0); // primeiro quadro na hora, mesmo antes da animação começar
    if (still) draw(0);
  }

  function draw(dt) {
    cx.clearRect(0, 0, W, H);
    var i, j, a, b, dx, dy, d, m, k;
    for (i = 0; i < pts.length; i++) {
      a = pts[i];
      if (dt) {
        // o cursor afasta de leve os pontos mais próximos
        if (mouse.on) {
          dx = a.x - mouse.x; dy = a.y - mouse.y; d = Math.sqrt(dx * dx + dy * dy);
          if (d < 110 && d > .01) { k = (1 - d / 110) * .05; a.vx += dx / d * k; a.vy += dy / d * k; }
        }
        a.vx *= .995; a.vy *= .995;
        var sp = Math.sqrt(a.vx * a.vx + a.vy * a.vy);
        if (sp < .08) { a.vx += (Math.random() - .5) * .02; a.vy += (Math.random() - .5) * .02; }
        if (sp > .9) { a.vx *= .9; a.vy *= .9; }
        a.x += a.vx * dt; a.y += a.vy * dt;
        if (a.x < -20) a.x = W + 20; else if (a.x > W + 20) a.x = -20;
        if (a.y < -20) a.y = H + 20; else if (a.y > H + 20) a.y = -20;
      }
    }
    cx.lineWidth = 1;
    for (i = 0; i < pts.length; i++) {
      a = pts[i];
      for (j = i + 1; j < pts.length; j++) {
        b = pts[j]; dx = a.x - b.x; dy = a.y - b.y; d = dx * dx + dy * dy;
        if (d > LINK * LINK) continue;
        d = Math.sqrt(d);
        var base = (1 - d / LINK);
        // proximidade do cursor ao meio da ligação
        m = 0;
        if (mouse.on) {
          var mx = (a.x + b.x) / 2 - mouse.x, my = (a.y + b.y) / 2 - mouse.y;
          m = Math.max(0, 1 - Math.sqrt(mx * mx + my * my) / REACH);
        }
        cx.strokeStyle = m > 0 ? "rgba(" + SINAL + "," + (base * (.10 + m * .6)).toFixed(3) + ")"
                               : "rgba(" + NEVOA + "," + (base * .10).toFixed(3) + ")";
        cx.beginPath(); cx.moveTo(a.x, a.y); cx.lineTo(b.x, b.y); cx.stroke();
        // de vez em quando um pulso de sinal percorre uma ligação
        if (dt && pulses.length < 6 && Math.random() < .00018) pulses.push({ a: a, b: b, t: 0 });
      }
    }
    for (i = 0; i < pts.length; i++) {
      a = pts[i]; m = 0;
      if (mouse.on) { dx = a.x - mouse.x; dy = a.y - mouse.y; m = Math.max(0, 1 - Math.sqrt(dx * dx + dy * dy) / REACH); }
      cx.fillStyle = m > 0 ? "rgba(" + SINAL + "," + (.35 + m * .65).toFixed(3) + ")" : "rgba(" + NEVOA + ",.32)";
      cx.beginPath(); cx.arc(a.x, a.y, a.r + m * 1.6, 0, 6.2832); cx.fill();
      // o cursor vira um nó: liga-se aos pontos mais próximos
      if (m > .35) {
        cx.strokeStyle = "rgba(" + SINAL + "," + ((m - .35) * .7).toFixed(3) + ")";
        cx.beginPath(); cx.moveTo(mouse.x, mouse.y); cx.lineTo(a.x, a.y); cx.stroke();
      }
    }
    for (i = pulses.length - 1; i >= 0; i--) {
      var p = pulses[i]; p.t += dt * .012;
      dx = p.a.x - p.b.x; dy = p.a.y - p.b.y;
      if (p.t >= 1 || dx * dx + dy * dy > LINK * LINK) { pulses.splice(i, 1); continue; }
      var px = p.a.x + (p.b.x - p.a.x) * p.t, py = p.a.y + (p.b.y - p.a.y) * p.t;
      cx.fillStyle = "rgba(" + SINAL + ",.9)";
      cx.beginPath(); cx.arc(px, py, 2, 0, 6.2832); cx.fill();
      cx.fillStyle = "rgba(" + SINAL + ",.18)";
      cx.beginPath(); cx.arc(px, py, 6, 0, 6.2832); cx.fill();
    }
  }

  function frame(t) {
    raf = 0;
    if (!visible || document.hidden) return;
    var dt = last ? Math.min((t - last) / 16.67, 3) : 1;
    last = t;
    draw(dt);
    raf = requestAnimationFrame(frame);
  }
  function play() { if (!still && !raf && visible && !document.hidden) { last = 0; raf = requestAnimationFrame(frame); } }

  hero.addEventListener("pointermove", function (e) {
    var r = hero.getBoundingClientRect();
    mouse.x = e.clientX - r.left; mouse.y = e.clientY - r.top; mouse.on = true;
    if (still) draw(0);
  }, { passive: true });
  function leave() { mouse.on = false; if (still) draw(0); }
  hero.addEventListener("pointerleave", leave);
  hero.addEventListener("pointercancel", leave);
  hero.addEventListener("pointerup", function (e) { if (e.pointerType !== "mouse") leave(); });

  var rt;
  window.addEventListener("resize", function () { clearTimeout(rt); rt = setTimeout(resize, 150); });
  document.addEventListener("visibilitychange", play);
  if ("IntersectionObserver" in window) {
    new IntersectionObserver(function (es) { visible = es[0].isIntersecting; play(); }).observe(hero);
  }
  resize();
  play();
})();
