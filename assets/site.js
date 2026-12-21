// godritron.com – language switch of the landing pages (English / Hungarian): ?lang=, then the saved choice, then the browser's language.
(function () {
  var KEY = 'godritron-lang';
  var q = new URLSearchParams(location.search).get('lang');
  var saved = null;
  try { saved = localStorage.getItem(KEY); } catch (e) { /* no storage */ }
  var lang = q === 'hu' || q === 'en' ? q : saved === 'hu' || saved === 'en' ? saved : ((navigator.language || '').slice(0, 2) === 'hu' ? 'hu' : 'en');
  function set(l) {
    lang = l;
    document.documentElement.lang = l;
    try { localStorage.setItem(KEY, l); } catch (e) { /* not saved */ }
    document.querySelectorAll('.lang button').forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.set === l)); });
    var t = document.querySelector('meta[name="title-' + l + '"]');
    if (t) document.title = t.content;
    var d = document.querySelector('meta[name="description-' + l + '"]'), dm = document.querySelector('meta[name="description"]');
    if (d && dm) dm.content = d.content;
    document.querySelectorAll('iframe[data-lang-src]').forEach(function (f) {
      if (f.contentWindow && f.dataset.loaded) f.contentWindow.postMessage({ lang: l }, '*');
      else f.src = f.dataset.langSrc + '?lang=' + l;
    });
  }
  document.addEventListener('DOMContentLoaded', function () {
    document.querySelectorAll('.lang button').forEach(function (b) { b.addEventListener('click', function () { set(b.dataset.set); }); });
    document.querySelectorAll('iframe[data-lang-src]').forEach(function (f) { f.addEventListener('load', function () { f.dataset.loaded = '1'; }); });
    set(lang);
  });
  document.documentElement.lang = lang;
  // the canonical address of the page: the Hungarian version is ?lang=hu, the English one has no parameter (see the hreflang links)
  if (document.querySelector('link[rel="alternate"][hreflang]')) {
    var c = document.createElement('link'); c.rel = 'canonical';
    c.href = location.origin + location.pathname + (q === 'hu' ? '?lang=hu' : '');
    document.head.appendChild(c);
  }
  // the embedded diagram tells its height
  window.addEventListener('message', function (e) {
    if (e.data && typeof e.data.diagramHeight === 'number') document.querySelectorAll('iframe.diagram').forEach(function (f) { if (f.contentWindow === e.source) f.style.height = Math.max(200, Math.min(4000, e.data.diagramHeight)) + 'px'; });
  });
})();
