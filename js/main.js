// RWAFEM site scripts: mobile menu, resource filters, form handling.
var RW = document.documentElement.lang === 'rw';
(function () {
  // Mobile navigation
  var toggle = document.querySelector('.nav-toggle');
  var links = document.querySelector('.nav-links');
  if (toggle && links) {
    toggle.addEventListener('click', function () {
      var open = links.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      toggle.textContent = open ? (RW ? 'Funga' : 'Close') : (RW ? 'Urutonde' : 'Menu');
    });
  }

  // Resource filters
  var filters = document.querySelectorAll('.filter');
  var items = document.querySelectorAll('.resource');
  filters.forEach(function (btn) {
    btn.addEventListener('click', function () {
      var type = btn.getAttribute('data-filter');
      filters.forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
      items.forEach(function (item) {
        item.hidden = !(type === 'all' || item.getAttribute('data-type') === type);
      });
    });
  });

  // Forms: if a form has a real action URL (e.g. Formspree), submit it there.
  // Until then, show a confirmation without sending anything.
  document.querySelectorAll('form[data-form]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      var action = form.getAttribute('action') || '';
      var status = form.querySelector('.form-status');
      if (action && action.indexOf('YOUR_FORM_ID') === -1) {
        e.preventDefault();
        fetch(action, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } })
          .then(function (r) {
            status.textContent = r.ok ? form.getAttribute('data-success') : (RW ? 'Hari ikitagenze neza. Mutwandikire kuri imeyili.' : 'Something went wrong. Please email us instead.');
            status.classList.add('show');
            if (r.ok) form.reset();
          })
          .catch(function () {
            status.textContent = (RW ? 'Hari ikitagenze neza. Mutwandikire kuri imeyili.' : 'Something went wrong. Please email us instead.');
            status.classList.add('show');
          });
        return;
      }
      e.preventDefault();
      status.textContent = (RW ? 'Iyi fishi ntirahuzwa, nta butumwa bwoherejwe.' : 'Preview only: this form is not connected yet, so nothing was sent.');
      status.classList.add('show');
    });
  });

  // Footer year
  var y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();
})();

// Read aloud: a "Listen" button on every page, using the browser's own voice.
(function () {
  if (!('speechSynthesis' in window)) return;
  var btn = document.createElement('button');
  btn.className = 'listen-btn';
  btn.type = 'button';
  btn.setAttribute('aria-label', RW ? 'Umva iyi paji' : 'Listen to this page');
  var LISTEN = RW ? 'Umva' : 'Listen', STOP = RW ? 'Hagarika' : 'Stop';
  btn.innerHTML = '<span aria-hidden="true">&#128266;</span> ' + LISTEN;
  document.body.appendChild(btn);
  var speaking = false;
  function stop() { window.speechSynthesis.cancel(); speaking = false; btn.innerHTML = '<span aria-hidden="true">&#128266;</span> ' + LISTEN; }
  btn.addEventListener('click', function () {
    if (speaking) { stop(); return; }
    var main = document.querySelector('main');
    var text = (main ? main.innerText : document.body.innerText).replace(/\s+\n/g, '\n');
    var parts = text.match(/[^.!?\n]+[.!?\n]*/g) || [text];
    var lang = document.documentElement.lang === 'rw' ? 'rw-RW' : 'en-GB';
    window.speechSynthesis.cancel();
    parts.forEach(function (t, i) {
      var u = new SpeechSynthesisUtterance(t.trim());
      u.lang = lang; u.rate = 0.95;
      if (i === parts.length - 1) u.onend = stop;
      window.speechSynthesis.speak(u);
    });
    speaking = true;
    btn.innerHTML = '<span aria-hidden="true">&#9632;</span> ' + STOP;
  });
  window.addEventListener('beforeunload', function () { window.speechSynthesis.cancel(); });
})();

// Movement: reveal cards and images as they scroll into view.
(function () {
  if (!('IntersectionObserver' in window) || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var els = document.querySelectorAll('.card, .pic, .logo-tile');
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { threshold: 0.12 });
  els.forEach(function (el) { el.classList.add('reveal'); io.observe(el); });
})();
