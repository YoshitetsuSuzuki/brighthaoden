/* ブライト覇王伝 公式サイト：動きと操作。外部ライブラリなし。 */
(() => {
  'use strict';
  const doc = document.documentElement;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));

  /* ヘッダー：スクロールで背景をつける／下のダウンロード帯 */
  const hdr = $('.hdr');
  const dock = $('.dock');
  const hero = $('.hero');
  const dl = $('#download');
  let dlVisible = false;
  const onScroll = () => {
    const y = scrollY;
    hdr.classList.toggle('is-solid', y > 40);
    if (dock) dock.classList.toggle('is-on', y > innerHeight * 0.8 && !dlVisible);
  };
  addEventListener('scroll', onScroll, { passive: true });
  onScroll();
  if (dl && 'IntersectionObserver' in window) {
    new IntersectionObserver(([e]) => { dlVisible = e.isIntersecting; onScroll(); }).observe(dl);
  }

  /* メニュー（スマホ） */
  const burger = $('.burger');
  const nav = $('#nav');
  const setMenu = (open) => {
    burger.setAttribute('aria-expanded', String(open));
    nav.classList.toggle('is-open', open);
  };
  burger.addEventListener('click', () => setMenu(burger.getAttribute('aria-expanded') !== 'true'));
  $$('#nav a').forEach(a => a.addEventListener('click', () => setMenu(false)));
  addEventListener('keydown', e => { if (e.key === 'Escape') setMenu(false); });

  /* いま見ている節をナビに */
  const links = $$('.nav ul a');
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (!e.isIntersecting) return;
      links.forEach(a => a.classList.toggle('is-here', a.getAttribute('href') === '#' + e.target.id));
    }), { rootMargin: '-45% 0px -50% 0px' });
    links.forEach(a => { const t = $(a.getAttribute('href')); if (t) io.observe(t); });
  }

  /* 出てくる演出 */
  const reveals = $$('.reveal');
  if (reduce.matches || !('IntersectionObserver' in window)) {
    reveals.forEach(el => el.classList.add('is-in'));
  } else {
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); }
    }), { rootMargin: '0px 0px -10% 0px', threshold: 0.08 });
    reveals.forEach(el => io.observe(el));
  }

  /* 奥行き（パララックス） */
  const layers = $$('[data-parallax]');
  let ticking = false;
  const parallax = () => {
    ticking = false;
    const vh = innerHeight;
    layers.forEach(el => {
      const box = el.parentElement.getBoundingClientRect();
      if (box.bottom < -100 || box.top > vh + 100) return;
      const k = parseFloat(el.dataset.parallax);
      const off = (box.top + box.height / 2 - vh / 2) * -k;
      el.style.transform = `translate3d(0, ${off.toFixed(1)}px, 0)`;
    });
  };
  const reqParallax = () => { if (!ticking) { ticking = true; requestAnimationFrame(parallax); } };
  if (!reduce.matches) {
    addEventListener('scroll', reqParallax, { passive: true });
    addEventListener('resize', reqParallax);
    parallax();
  }

  /* 測定の数字：ぐるぐる回って、最後に「1」で止まる */
  const meter = $('[data-meter]');
  if (meter && !reduce.matches) {
    const start = performance.now() + 1700;
    const dur = 1500;
    const tick = (now) => {
      const t = (now - start) / dur;
      if (t < 0) { requestAnimationFrame(tick); return; }
      if (t < 1) {
        // 勢いよく上がって、ふっと落ちる
        const peak = Math.floor(9999 * Math.sin(Math.min(t, 1) * Math.PI) ** 0.6);
        meter.textContent = String(Math.max(1, peak + Math.floor(Math.random() * 9)));
        requestAnimationFrame(tick);
      } else {
        meter.textContent = '1';
        meter.classList.add('is-final');
      }
    };
    requestAnimationFrame(tick);
  }

  /* 光の粒（ヒーロー） */
  const cv = $('.hero__motes');
  if (cv && !reduce.matches) {
    const ctx = cv.getContext('2d');
    let w = 0, h = 0, dpr = 1, motes = [], running = true, raf = 0;
    const size = () => {
      dpr = Math.min(devicePixelRatio || 1, 2);
      w = cv.clientWidth; h = cv.clientHeight;
      cv.width = w * dpr; cv.height = h * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      const n = Math.round(Math.min(70, w * h / 22000));
      motes = Array.from({ length: n }, () => ({
        x: Math.random() * w, y: Math.random() * h, r: Math.random() * 1.8 + 0.4,
        vy: -(Math.random() * 0.25 + 0.08), vx: (Math.random() - 0.5) * 0.15,
        a: Math.random() * Math.PI * 2, s: Math.random() * 0.02 + 0.006,
      }));
    };
    const draw = () => {
      ctx.clearRect(0, 0, w, h);
      for (const m of motes) {
        m.x += m.vx; m.y += m.vy; m.a += m.s;
        if (m.y < -10) { m.y = h + 10; m.x = Math.random() * w; }
        const al = 0.25 + 0.55 * (0.5 + 0.5 * Math.sin(m.a));
        const g = ctx.createRadialGradient(m.x, m.y, 0, m.x, m.y, m.r * 5);
        g.addColorStop(0, `rgba(255,233,184,${al})`);
        g.addColorStop(1, 'rgba(255,200,120,0)');
        ctx.fillStyle = g;
        ctx.beginPath(); ctx.arc(m.x, m.y, m.r * 5, 0, Math.PI * 2); ctx.fill();
      }
      if (running) raf = requestAnimationFrame(draw);
    };
    size(); draw();
    addEventListener('resize', size);
    new IntersectionObserver(([e]) => {
      running = e.isIntersecting;
      cancelAnimationFrame(raf);
      if (running) raf = requestAnimationFrame(draw);
    }).observe(hero);
    document.addEventListener('visibilitychange', () => {
      running = !document.hidden;
      cancelAnimationFrame(raf);
      if (running) raf = requestAnimationFrame(draw);
    });
  }

  /* 登場人物のタブ（矢印キーにも対応） */
  const tabs = $$('.cast__tab');
  const select = (tab, focus) => {
    tabs.forEach(t => {
      const on = t === tab;
      t.setAttribute('aria-selected', String(on));
      t.tabIndex = on ? 0 : -1;
      $('#' + t.getAttribute('aria-controls')).hidden = !on;
    });
    if (focus) tab.focus();
    if (matchMedia('(max-width: 960px)').matches) tab.scrollIntoView({ block: 'nearest', inline: 'center', behavior: reduce.matches ? 'auto' : 'smooth' });
  };
  tabs.forEach((t, i) => {
    t.addEventListener('click', () => select(t, false));
    t.addEventListener('keydown', e => {
      const k = e.key;
      let j = -1;
      if (k === 'ArrowDown' || k === 'ArrowRight') j = (i + 1) % tabs.length;
      else if (k === 'ArrowUp' || k === 'ArrowLeft') j = (i - 1 + tabs.length) % tabs.length;
      else if (k === 'Home') j = 0;
      else if (k === 'End') j = tabs.length - 1;
      if (j >= 0) { e.preventDefault(); select(tabs[j], true); }
    });
  });

  /* 画面写真の拡大 */
  const lb = $('.lb');
  if (lb && typeof lb.showModal === 'function') {
    const img = $('img', lb);
    $$('.ss__btn').forEach(b => b.addEventListener('click', () => {
      img.src = b.dataset.full;
      img.alt = b.getAttribute('aria-label') || '';
      lb.showModal();
    }));
    $('.lb__x', lb).addEventListener('click', () => lb.close());
    lb.addEventListener('click', e => { if (e.target === lb) lb.close(); });
  }

  /* 端末に合うストアを先に */
  const ua = navigator.userAgent;
  const first = /android/i.test(ua) ? 'android' : /iphone|ipad|ipod/i.test(ua) ? 'ios' : '';
  if (first) $$('.stores').forEach(s => {
    const a = $(`[data-store="${first}"]`, s);
    if (a) s.prepend(a);
  });
})();
