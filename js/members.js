// Rwafem members: reads images/members/members.txt, one line per member:
//   01 = Full Name | Role or organisation (optional)
// Photo for line 01 = images/members/01.jpg (or .png / .jpeg). No photo? Initials are shown.
(function () {
  var grid = document.getElementById('members-grid');
  if (!grid) return;
  var empty = document.getElementById('members-empty');
  var colours = ['purple', 'yellow', 'green', 'red'];
  function initials(n) { return n.split(/\s+/).filter(Boolean).slice(0, 2).map(function (w) { return w[0].toUpperCase(); }).join(''); }
  function card(num, name, role, i) {
    var el = document.createElement('figure');
    el.className = 'member';
    var ph = document.createElement('div');
    ph.className = 'member-photo member-photo--' + colours[i % 4];
    ph.textContent = initials(name);
    var exts = ['jpg', 'jpeg', 'png', 'webp', 'JPG'], k = 0;
    (function tryNext() {
      if (k >= exts.length) return;
      var img = new Image();
      img.alt = name;
      img.onload = function () { ph.textContent = ''; ph.appendChild(img); };
      img.onerror = function () { k++; tryNext(); };
      img.src = 'images/members/' + num + '.' + exts[k];
    })();
    var cap = document.createElement('figcaption');
    var b = document.createElement('b'); b.textContent = name; cap.appendChild(b);
    if (role) { var r = document.createElement('span'); r.textContent = role; cap.appendChild(r); }
    el.appendChild(ph); el.appendChild(cap);
    return el;
  }
  fetch('images/members/members.txt').then(function (r) { return r.ok ? r.text() : ''; }).then(function (t) {
    var i = 0;
    t.split(/\r?\n/).forEach(function (line) {
      var m = line.match(/^\s*(\d+)\s*=\s*([^|]+?)\s*(?:\|\s*(.+))?$/);
      if (!m) return;
      var num = m[1].length < 2 ? '0' + m[1] : m[1];
      grid.appendChild(card(num, m[2].trim(), (m[3] || '').trim(), i++));
    });
    if (i && empty) empty.style.display = 'none';
  }).catch(function () {});
})();
