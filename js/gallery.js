// Rwafem gallery: shows every photo named 01.jpg, 02.jpg, 03.jpg ... in images/gallery/.
// To add a photo: upload it to images/gallery/ with the next number. Nothing else to change.
// Optional captions: add a line to images/gallery/captions.txt like:  03 = Healing space, Kigali, 2026
(function () {
  var grid = document.getElementById('gallery');
  if (!grid) return;
  var empty = document.getElementById('gallery-empty');
  var exts = ['jpg', 'jpeg', 'png', 'webp', 'JPG', 'JPEG', 'PNG'];
  var captions = {};
  var MAX = 300, misses = 0, found = 0;

  function pad(n) { return n < 10 ? '0' + n : '' + n; }
  function probe(name, i, cb) {
    if (i >= exts.length) return cb(null);
    var src = 'images/gallery/' + name + '.' + exts[i];
    var im = new Image();
    im.onload = function () { cb(src); };
    im.onerror = function () { probe(name, i + 1, cb); };
    im.src = src;
  }
  function add(src, num) {
    var cap = captions[num] || '';
    var fig = document.createElement('figure');
    fig.className = 'pic gal-item';
    var img = document.createElement('img');
    img.src = src; img.loading = 'lazy'; img.alt = cap || 'Rwafem photo ' + num;
    fig.appendChild(img);
    if (cap) { var fc = document.createElement('figcaption'); fc.textContent = cap; fig.appendChild(fc); }
    fig.tabIndex = 0;
    fig.addEventListener('click', function () { open(src, cap); });
    fig.addEventListener('keydown', function (e) { if (e.key === 'Enter') open(src, cap); });
    grid.appendChild(fig);
    if (empty) empty.style.display = 'none';
  }
  function next(n) {
    if (n > MAX || misses >= 3) return;
    var name = pad(n);
    probe(name, 0, function (src) {
      if (src) { misses = 0; found++; add(src, name); } else { misses++; }
      next(n + 1);
    });
  }
  // Lightbox
  var box = document.getElementById('lightbox');
  function open(src, cap) {
    if (!box) return;
    box.querySelector('img').src = src;
    box.querySelector('img').alt = cap || '';
    box.querySelector('.lightbox-cap').textContent = cap;
    box.hidden = false;
  }
  if (box) {
    box.addEventListener('click', function (e) { if (e.target !== box.querySelector('img')) box.hidden = true; });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') box.hidden = true; });
  }
  function start() { next(1); }
  try {
    fetch('images/gallery/captions.txt').then(function (r) { return r.ok ? r.text() : ''; }).then(function (t) {
      t.split(/\r?\n/).forEach(function (line) {
        var m = line.match(/^\s*(\d+)\s*=\s*(.+)$/);
        if (m) captions[pad(parseInt(m[1], 10))] = m[2].trim();
      });
    }).catch(function () {}).then(start);
  } catch (e) { start(); }
})();
