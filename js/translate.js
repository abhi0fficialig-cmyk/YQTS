/* YQTS — Arabic by default + Translate button (Arabic <-> English) */
(function () {
  'use strict';
  var KEY = 'yqts-lang';
  var lang = localStorage.getItem(KEY) || 'ar';           // Arabic is the default
  var host = location.hostname;

  function setCookie(v) {
    var base = 'googtrans=' + v + ';path=/;';
    document.cookie = base;
    if (host && host.indexOf('.') > -1) document.cookie = base + 'domain=' + host + ';';
  }
  function clearCookie() {
    var past = 'googtrans=;path=/;expires=Thu, 01 Jan 1970 00:00:00 GMT;';
    document.cookie = past;
    if (host && host.indexOf('.') > -1) document.cookie = past + 'domain=' + host + ';';
  }

  if (lang === 'ar') setCookie('/en/ar'); else clearCookie();

  var html = document.documentElement;
  html.setAttribute('lang', lang);
  html.setAttribute('dir', 'ltr');
  // Right-to-left layout only once the Arabic text is really on the page,
  // so English text is never shown in a mirrored layout (e.g. if translation fails).
  function isTranslated() { return html.classList.contains('translated-rtl'); }
  if (lang === 'ar') {
    new MutationObserver(function () {
      var want = isTranslated() ? 'rtl' : 'ltr';
      if (html.getAttribute('dir') !== want) html.setAttribute('dir', want);
      if (html.getAttribute('lang') !== 'ar') html.setAttribute('lang', 'ar');
    }).observe(html, { attributes: true, attributeFilter: ['class', 'lang', 'dir'] });
  }

  var css = document.createElement('style');
  css.textContent =
    '.goog-te-banner-frame,.skiptranslate iframe,#goog-gt-tt,.goog-te-balloon-frame{display:none!important}' +
    'body{top:0!important}.goog-text-highlight{background:none!important;box-shadow:none!important}' +
    '#google_translate_element{position:absolute;width:0;height:0;overflow:hidden}' +
    '.lang-btn{display:inline-flex;align-items:center;gap:.4rem;height:2.6rem;padding:0 1rem;border-radius:999px;' +
    'border:1.5px solid currentColor;background:transparent;color:inherit;font:600 .85rem/1 inherit;cursor:pointer;white-space:nowrap}' +
    '.lang-btn:hover{background:rgba(127,127,127,.15)}' +
    '[dir=rtl] .header-in,[dir=rtl] .header-cta{direction:rtl}';
  document.head.appendChild(css);

  // Arabic: keep the preloader on screen until the translation is in place,
  // so visitors never see English first. Max hold 6s, then it leaves anyway.
  if (lang === 'ar') {
    var pl = document.getElementById('preloader');
    if (pl && performance.now() < 2000) {
      var hold = document.createElement('style');
      hold.textContent = 'html.tr-hold .preloader,html.tr-hold .pl-inner{animation:none!important}';
      document.head.appendChild(hold);
      html.classList.add('tr-hold');
      var released = false;
      var release = function () {
        if (released) return; released = true;
        var t = performance.now() / 1000;
        pl.style.animationDelay = Math.max(0, 2.3 - t) + 's';
        var inner = pl.querySelector('.pl-inner');
        if (inner) inner.style.animationDelay = Math.max(0, 2.2 - t) + 's';
        html.classList.remove('tr-hold');
      };
      setTimeout(release, 6000);
      new MutationObserver(function (m, o) {
        if (html.classList.contains('translated-rtl')) { o.disconnect(); setTimeout(release, 500); }
      }).observe(html, { attributes: true, attributeFilter: ['class'] });
    }
  }

  function addButton() {
    var host = document.querySelector('.header-cta');
    if (!host || document.getElementById('langBtn')) return;
    var b = document.createElement('button');
    b.id = 'langBtn'; b.type = 'button'; b.className = 'lang-btn notranslate';
    b.setAttribute('translate', 'no');
    b.setAttribute('aria-label', lang === 'ar' ? 'Translate to English' : 'الترجمة إلى العربية');
    b.innerHTML = '<span>🌐</span><span>' + (lang === 'ar' ? 'English' : 'العربية') + '</span>';
    b.addEventListener('click', function () {
      localStorage.setItem(KEY, lang === 'ar' ? 'en' : 'ar');
      location.reload();
    });
    host.insertBefore(b, host.firstChild);

    // mobile menu copy
    var mm = document.getElementById('mmenu');
    if (mm && !document.getElementById('langBtnM')) {
      var m = b.cloneNode(true); m.id = 'langBtnM';
      m.style.margin = '1rem';
      m.addEventListener('click', function () { b.click(); });
      mm.appendChild(m);
    }
  }

  window.googleTranslateElementInit = function () {
    new google.translate.TranslateElement(
      { pageLanguage: 'en', includedLanguages: 'en,ar', autoDisplay: false }, 'google_translate_element');
    forceArabic();
  };

  // Pick Arabic in Google's (hidden) language menu directly. This works even where the
  // googtrans cookie can't be stored (e.g. the site opened as a local file), and it is
  // re-applied every few seconds if the page ever falls back to English.
  function forceArabic() {
    if (lang !== 'ar' || isTranslated()) return;
    var sel = document.querySelector('select.goog-te-combo');
    if (!sel || !sel.options.length) return;
    sel.value = 'ar';
    sel.dispatchEvent(new Event('change'));
  }
  if (lang === 'ar') {
    var tries = 0;
    var fast = setInterval(function () { forceArabic(); if (isTranslated() || ++tries > 40) clearInterval(fast); }, 250);
    setInterval(forceArabic, 3000);
  }

  /* Hand-written Arabic for headings with a highlighted (script) word.
     Machine translation splits these at the highlight and gets them wrong
     (e.g. "done right" -> "right" as a direction), so they are set here directly. */
  var S = function (t) { return '<span class="script">' + t + '</span>'; };
  var NEED = {
    'ac maintenance': 'صيانة المكيفات', 'aluminium': 'أعمال الألمنيوم', 'block work': 'أعمال البلوك',
    'demolition': 'أعمال الهدم', 'electrical': 'أعمال الكهرباء', 'fit-out': 'أعمال التشطيبات',
    'gypsum': 'أعمال الجبس', 'interior design': 'التصميم الداخلي', 'maintenance': 'الصيانة',
    'painting': 'أعمال الدهان', 'plaster': 'أعمال اللياسة', 'plumbing': 'أعمال السباكة',
    'renovation': 'التجديد', 'technical services': 'الخدمات الفنية', 'tiling': 'أعمال البلاط',
    'top lists': 'اختيار أفضل شركة'
  };
  var AR = {
    'about yqts': 'تعرّف على ' + S('YQTS'),
    'contact us': 'تواصل ' + S('معنا'),
    'from quick fixes to full makeovers': 'من الإصلاحات السريعة إلى ' + S('التجديد الشامل'),
    "jobs we've finished": 'مشاريع ' + S('أنجزناها'),
    'keep reading': 'تابع ' + S('القراءة'),
    'our blog': S('مدوّنتنا'),
    'our gallery': 'معرض ' + S('أعمالنا'),
    'our services': S('خدماتنا'),
    'questions we get asked a lot': 'أسئلة ' + S('يكثر طرحها'),
    'renovation & repairs, done right.': 'التجديد والإصلاح،<br>بكل ' + S('إتقان.'),
    'straight from the job site': 'مباشرة من ' + S('موقع العمل'),
    'tell us what needs doing': 'أخبرنا ' + S('بما تحتاجه'),
    'twelve services, one team': 'اثنتا عشرة خدمة، ' + S('فريق واحد'),
    'what we deliver': 'ما ' + S('نقدّمه'),
    "what we do and where we're heading": 'ما نقوم به ' + S('وإلى أين نتجه'),
    'why dubai calls yqts': 'لماذا يختار أهل دبي ' + S('YQTS'),
    'why choose yqts': 'لماذا تختار ' + S('YQTS'),
    'your home and building, looked after': 'منزلك ومبناك، ' + S('في أيدٍ أمينة')
  };
  function headingKey(el) {
    var c = el.cloneNode(true);
    var brs = c.querySelectorAll('br');
    for (var i = 0; i < brs.length; i++) brs[i].parentNode.replaceChild(document.createTextNode(' '), brs[i]);
    return c.textContent.replace(/[’‘]/g, "'").replace(/\s+/g, ' ').replace(/\s+([,.?!])/g, '$1').trim().toLowerCase();
  }
  function arabicHeadings() {
    var els = document.querySelectorAll('h1, h2, h3, h4, p');
    for (var i = 0; i < els.length; i++) {
      var el = els[i];
      if (!el.querySelector('.script')) continue;
      var k = headingKey(el), ar = AR[k];
      if (!ar) {
        var m = k.match(/^need (.+) help in dubai\?$/);
        if (m && NEED[m[1]]) ar = 'تحتاج مساعدة في ' + S(NEED[m[1]]) + ' في دبي؟';
      }
      if (!ar) continue;
      el.innerHTML = ar;
      el.classList.add('notranslate');
      el.setAttribute('translate', 'no');
    }
  }

  function load() {
    addButton();
    if (lang !== 'ar') return;                              // English: no translation needed
    arabicHeadings();
    var d = document.createElement('div'); d.id = 'google_translate_element';
    document.body.appendChild(d);
    var s = document.createElement('script');
    s.src = 'https://translate.google.com/translate_a/element.js?cb=googleTranslateElementInit';
    document.body.appendChild(s);
  }

  // Safety net: reveal any scroll-animated element that has reached the viewport
  // (IntersectionObserver can miss tall/translated elements, leaving sections hidden)
  function revealSweep() {
    var vh = window.innerHeight || 800;
    var els = document.querySelectorAll('[data-reveal]:not(.in), [data-split]:not(.in)');
    for (var i = 0; i < els.length; i++) {
      var r = els[i].getBoundingClientRect();
      var el = els[i];
      var host = el.dataset.reveal === 'clip' && el.parentElement ? el.parentElement.getBoundingClientRect() : r;
      if (host.top < vh * 0.92) el.classList.add('in');
    }
  }
  window.addEventListener('scroll', revealSweep, { passive: true });
  window.addEventListener('resize', revealSweep);
  setInterval(revealSweep, 600);

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', load); else load();
})();
