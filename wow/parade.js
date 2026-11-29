/* 와우 포인트 39 · 뒷장 행렬 — 완성된 HTML 덱에 한 줄로 덧입히는 표지 연출 (손으로 쓴 파일, scripts/wow.py 가 만들지 않음)
   덱 맨 끝(</body> 앞)에:
     <script src="https://szxv7704-dot.github.io/design-reference-gallery/wow/parade.js"></script>
   하는 일: 표지를 덮은 막이 위로 걷힘 → 표지 제목이 글자마다 아래에서 솟음 → 표지가 흐려지고
            덱의 뒷장들(실제 장을 그대로 떠서 줄인 것)이 가운데에 한 줄로 흘러감 → 2장이 다가와 화면 가득 → 덱이 2장으로 넘어감
   덱을 고치면 줄도 저절로 바뀐다(장을 그때그때 뜬다). 덱 엔진은 건드리지 않고, 끝나면 → 키를 한 번 보낸다(window.DECK 이 있으면 DECK.next()).
   설정(script 태그에 data-*):
     data-dir="down|up"    뒷장이 내려오기(기본) · 올라오기
     data-count="8"        줄에 세울 뒷장 수(2장부터)
     data-slides=".slide"  장을 찾는 선택자(같은 부모 아래 장만)
     data-title="h1"       솟아오를 표지 제목(표지 안에서 찾음, 없으면 제목 솟기 없이)
     data-curtain="#f4f4f2" 막 색, "none" 이면 막 없이
     data-auto="0"         자동 재생 끄기(그때는 Parade.play() 로)
   표지가 보일 때만 돈다(주소가 #3 처럼 다른 장이면 안 돎). 움직임 줄이기 설정이면 돌지 않는다.
   표지에 덱 자체의 긴 오프닝(1.2초 넘게 남은 움직임)이 있으면 막 · 제목 솟기는 건너뛰고, 그 오프닝이 끝난 뒤 줄을 세운다.
   도는 중에 키를 누르거나 화면을 누르면 바로 끝나고, 그 키는 덱이 그대로 받는다. */
(function () {
  'use strict';
  if (window.Parade) return;
  var me = document.currentScript, ds = (me && me.dataset) || {};
  var CFG = {
    dir: ds.dir === 'up' ? 'up' : 'down', count: Math.max(2, Math.min(16, +ds.count || 8)),
    slides: ds.slides || '.slide', title: ds.title || 'h1, [data-parade-title]',
    curtain: ds.curtain || '#f4f4f2', auto: ds.auto !== '0'
  };
  var RM = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var EO = 'cubic-bezier(.16,1,.3,1)', EIO = 'cubic-bezier(.87,0,.13,1)';
  var run = null;

  var css = '.pd-ov{position:absolute;left:0;top:0;overflow:hidden;pointer-events:none;z-index:2147483000;contain:layout paint}' +
    '.pd-cu{position:absolute;inset:0}' +
    '.pd-st{position:absolute;top:0;display:flex;flex-direction:column}' +
    '.pd-card{position:relative;flex:none;overflow:hidden;border-radius:6px;box-shadow:0 18px 40px -12px rgba(0,0,0,.55)}' +
    '.pd-in{position:absolute;left:0;top:0;transform-origin:0 0;overflow:hidden}' +
    '.pd-big{position:absolute;left:0;top:0;overflow:hidden;transform-origin:50% 50%;box-shadow:0 30px 80px -20px rgba(0,0,0,.6)}' +
    '.pd-clone,.pd-clone *{animation-delay:0s!important;animation-duration:0s!important;animation-iteration-count:1!important;transition:none!important}' +
    '.pd-clone{visibility:visible!important;opacity:1!important;position:absolute!important;left:0!important;top:0!important;margin:0!important;transform:none!important}' +
    '.pd-m{display:inline-block;overflow:hidden;vertical-align:bottom;padding-bottom:.1em;margin-bottom:-.1em}.pd-c{display:inline-block}';

  function ready(fn) { document.readyState === 'loading' ? document.addEventListener('DOMContentLoaded', fn) : fn(); }
  function wait(ms) { return new Promise(function (r) { setTimeout(r, ms); }); }
  function shown(el) { var s = getComputedStyle(el); return s.display !== 'none' && s.visibility !== 'hidden' && +s.opacity > .05; }

  function findSlides() {
    var all = [].slice.call(document.querySelectorAll(CFG.slides)).filter(function (e) { return !e.closest('.pd-ov'); });
    if (!all.length) return [];
    var parent = all[0].parentElement;
    return all.filter(function (e) { return e.parentElement === parent; });
  }

  // 장 하나를 떠서 W×H 크기 그대로 둔다(줄이는 건 감싼 쪽에서)
  function clone(slide, W, H) {
    var c = slide.cloneNode(true);
    [c].concat([].slice.call(c.querySelectorAll('[id]'))).forEach(function (e) { e.removeAttribute('id'); });
    [].forEach.call(c.querySelectorAll('[data-step]'), function (e) { e.classList.add('is-shown'); });
    [].forEach.call(c.querySelectorAll('video,audio'), function (e) { e.removeAttribute('autoplay'); e.pause && e.pause(); });
    c.classList.add('pd-clone', 'is-on', 'on', 'play', 'active', 'current');
    c.setAttribute('aria-hidden', 'true'); c.style.width = W + 'px'; c.style.height = H + 'px';
    var oc = slide.querySelectorAll('canvas'), cc = c.querySelectorAll('canvas');
    for (var i = 0; i < oc.length && i < cc.length; i++) { try { cc[i].getContext('2d').drawImage(oc[i], 0, 0); } catch (e) {} }
    return c;
  }
  function fixDisplay(c, ref) { if (getComputedStyle(c).display === 'none') c.style.setProperty('display', getComputedStyle(ref).display === 'none' ? 'block' : getComputedStyle(ref).display, 'important'); }

  // 표지 제목을 글자마다 가면(위가 잘린 칸) 안에 넣는다. 끝나면 원래대로 돌려 놓는다
  function split(el) {
    var keep = el.innerHTML, chars = [], walk = document.createTreeWalker(el, NodeFilter.SHOW_TEXT), nodes = [], n;
    while ((n = walk.nextNode())) nodes.push(n);
    nodes.forEach(function (t) {
      var f = document.createDocumentFragment();
      Array.from(t.nodeValue).forEach(function (ch) {
        if (/\s/.test(ch)) { f.appendChild(document.createTextNode(ch)); return; }
        var m = document.createElement('span'), c = document.createElement('span');
        m.className = 'pd-m'; c.className = 'pd-c'; c.textContent = ch; m.appendChild(c); f.appendChild(m); chars.push(c);
      });
      t.parentNode.replaceChild(f, t);
    });
    return { chars: chars, restore: function () { el.innerHTML = keep; } };
  }

  function advance() {
    if (window.DECK && typeof DECK.next === 'function') return DECK.next();
    var o = { key: 'ArrowRight', code: 'ArrowRight', keyCode: 39, which: 39, bubbles: true, cancelable: true };
    document.dispatchEvent(new KeyboardEvent('keydown', o)); document.dispatchEvent(new KeyboardEvent('keyup', o));
  }

  function play(opt) {
    opt = opt || {}; var dir = opt.dir || CFG.dir;
    stop();
    var slides = findSlides(); if (slides.length < 3) return Promise.resolve(false);
    var cover = slides[0], stage = cover.parentElement;
    if (!shown(cover)) return Promise.resolve(false);
    var W = cover.offsetWidth || stage.offsetWidth, H = cover.offsetHeight || stage.offsetHeight;
    if (!W || !H) return Promise.resolve(false);
    if (!document.getElementById('pd-css')) { var st = document.createElement('style'); st.id = 'pd-css'; st.textContent = css; document.head.appendChild(st); }
    if (getComputedStyle(stage).position === 'static') stage.style.position = 'relative';

    // 덱 자체 오프닝이 길게 남았는지(무한 반복은 빼고)
    var own = (cover.getAnimations ? cover.getAnimations({ subtree: true }) : []).filter(function (a) {
      var t = a.effect && a.effect.getComputedTiming && a.effect.getComputedTiming();
      return t && isFinite(t.endTime) && a.playState === 'running' && t.endTime - (a.currentTime || 0) > 0;
    });
    var ownLeft = own.reduce(function (m, a) { return Math.max(m, a.effect.getComputedTiming().endTime - (a.currentTime || 0)); }, 0);
    var ownOpening = ownLeft > 1200;
    var me = { alive: true, anims: [], undo: [] }; run = me;
    var A = function (el, kf, o) { var a = el.animate(kf, Object.assign({ fill: 'both' }, o)); me.anims.push(a); return a; };
    var alive = function () { return me.alive && run === me; };

    var ov = document.createElement('div'); ov.className = 'pd-ov'; ov.setAttribute('aria-hidden', 'true');
    ov.style.width = W + 'px'; ov.style.height = H + 'px'; ov.style.left = cover.offsetLeft + 'px'; ov.style.top = cover.offsetTop + 'px';
    stage.appendChild(ov); me.undo.push(function () { ov.remove(); });

    // 막
    var cu = null;
    if (CFG.curtain !== 'none' && !ownOpening) { cu = document.createElement('div'); cu.className = 'pd-cu'; cu.style.background = CFG.curtain; ov.appendChild(cu); }
    // 제목
    var tEl = cover.querySelector(CFG.title), sp = null;
    if (!ownOpening && tEl && tEl.textContent.trim().length && tEl.textContent.trim().length <= 40) {
      sp = split(tEl); me.undo.push(sp.restore);
      sp.chars.forEach(function (c) { A(c, [{ transform: 'translateY(115%)' }], { duration: 1 }); });
    }
    // 줄에 세울 뒷장 · 마지막에 펼칠 2장
    var k = .25, cw = W * k, ch = H * k, gap = Math.round(W * .016);
    var pages = slides.slice(1, 1 + CFG.count);
    var strip = document.createElement('div'); strip.className = 'pd-st';
    strip.style.left = (W - cw) / 2 + 'px'; strip.style.width = cw + 'px'; strip.style.gap = gap + 'px'; strip.style.opacity = '0';   // visibility 는 안 됨(뜬 장이 visible 을 강제)
    (dir === 'down' ? pages.slice().reverse() : pages).forEach(function (s) {   // 내려올 때는 맨 아래 장이 먼저 보이므로 2장을 맨 아래에
      var card = document.createElement('div'), inn = document.createElement('div'), c = clone(s, W, H);
      card.className = 'pd-card'; card.style.width = cw + 'px'; card.style.height = ch + 'px';
      card.style.background = getComputedStyle(s).backgroundColor === 'rgba(0, 0, 0, 0)' ? getComputedStyle(stage).backgroundColor : '';
      inn.className = 'pd-in'; inn.style.width = W + 'px'; inn.style.height = H + 'px'; inn.style.transform = 'scale(' + k + ')';
      inn.appendChild(c); card.appendChild(inn); strip.appendChild(card);
    });
    var big = document.createElement('div'), bc = clone(slides[1], W, H);
    big.className = 'pd-big'; big.style.width = W + 'px'; big.style.height = H + 'px'; big.style.opacity = '0';
    big.appendChild(bc); ov.insertBefore(strip, cu); ov.insertBefore(big, cu);
    [].forEach.call(strip.querySelectorAll('.pd-clone'), function (c, i) { fixDisplay(c, pages[0]); });
    fixDisplay(bc, slides[1]);

    // 누르면 바로 끝(그 키는 덱이 받음)
    var skip = function (e) { if (e.isTrusted) finish(false); };
    addEventListener('keydown', skip, true); addEventListener('pointerdown', skip, true);
    me.undo.push(function () { removeEventListener('keydown', skip, true); removeEventListener('pointerdown', skip, true); });

    function finish() { if (run !== me) return; me.alive = false; me.anims.forEach(function (a) { try { a.cancel(); } catch (e) {} }); me.undo.reverse().forEach(function (f) { try { f(); } catch (e) {} }); run = null; }
    me.finish = finish;

    return (async function () {
      if (ownOpening) { await wait(Math.min(ownLeft, 6000) + 1200); if (!alive()) return false; }
      if (cu) A(cu, [{ clipPath: 'inset(0 0 0 0)' }, { clipPath: 'inset(0 0 100% 0)' }], { duration: 900, delay: 150, easing: EIO });
      if (!ownOpening) { await wait(650); if (!alive()) return false; }
      if (sp) { var n = sp.chars.length, step = Math.min(60, 700 / n); sp.chars.forEach(function (c, i) { A(c, [{ transform: 'translateY(115%)' }, { transform: 'none' }], { duration: 950, delay: i * step, easing: EO }); }); }
      if (!ownOpening) { await wait(sp ? 2000 : 1200); if (!alive()) return false; }
      A(cover, [{ opacity: 1 }, { opacity: .28 }], { duration: 500, easing: 'ease' });
      await wait(250); if (!alive()) return false;
      var SH = strip.offsetHeight, dur = Math.max(2200, Math.min(3600, 1200 + pages.length * 280));
      var from = dir === 'down' ? -SH - 40 : H + 40, to = dir === 'down' ? H + 40 : -SH - 40;
      strip.style.opacity = '1';
      A(strip, [{ transform: 'translateY(' + from + 'px)' }, { transform: 'translateY(' + to + 'px)' }], { duration: dur, easing: 'cubic-bezier(.45,0,.25,1)' });
      await wait(dur * .7); if (!alive()) return false;
      big.style.opacity = '1';
      A(big, [{ transform: 'translateY(' + (dir === 'down' ? -H : H) + 'px) scale(' + k + ')' }, { transform: 'translateY(0) scale(' + k + ')' }], { duration: 900, easing: EO });
      await wait(1050); if (!alive()) return false;
      A(big, [{ transform: 'translateY(0) scale(' + k + ')', borderRadius: '6px' }, { transform: 'none', borderRadius: '0px' }], { duration: 1000, easing: EIO });
      await wait(1050); if (!alive()) return false;
      advance();
      await wait(450); if (!alive()) return false;
      A(ov, [{ opacity: 1 }, { opacity: 0 }], { duration: 250 });
      await wait(260); finish(); return true;
    })();
  }
  function stop() { if (run && run.finish) run.finish(); }

  window.Parade = { play: play, stop: stop, config: CFG };
  ready(function () {
    if (!CFG.auto || RM) return;
    var go = function () { setTimeout(function () { play(); }, 300); };
    document.fonts && document.fonts.ready ? document.fonts.ready.then(go) : go();
  });
})();
