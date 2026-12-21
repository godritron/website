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
  // the embedded diagram tells its height
  window.addEventListener('message', function (e) {
    if (e.data && typeof e.data.diagramHeight === 'number') document.querySelectorAll('iframe.diagram').forEach(function (f) { if (f.contentWindow === e.source) f.style.height = (e.data.diagramHeight + 4) + 'px'; });
  });
})();
