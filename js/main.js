// RWAFEM site scripts: mobile menu, resource filters, form handling.
(function () {
  // Mobile navigation
  var toggle = document.querySelector('.nav-toggle');
  var links = document.querySelector('.nav-links');
  if (toggle && links) {
    toggle.addEventListener('click', function () {
      var open = links.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      toggle.textContent = open ? 'Close' : 'Menu';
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
            status.textContent = r.ok ? form.getAttribute('data-success') : 'Something went wrong. Please email us instead.';
            status.classList.add('show');
            if (r.ok) form.reset();
          })
          .catch(function () {
            status.textContent = 'Something went wrong. Please email us instead.';
            status.classList.add('show');
          });
        return;
      }
      e.preventDefault();
      status.textContent = 'Preview only: this form is not connected yet, so nothing was sent.';
      status.classList.add('show');
    });
  });

  // Footer year
  var y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();
})();
