// Marks that scripts run, so sections can ease in; without it everything is simply visible.
document.documentElement.classList.add('js');
(function () {
  var parts = document.querySelectorAll('.tools, .install, .facts');
  if ('IntersectionObserver' in window) {
    var seen = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('shown'); seen.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -12% 0px' });
    parts.forEach(function (el) { el.classList.add('reveal'); seen.observe(el); });
  }
  var mast = document.querySelector('.masthead');
  var lift = function () { mast.classList.toggle('raised', window.scrollY > 8); };
  window.addEventListener('scroll', lift, { passive: true }); lift();
})();

// Home page: the tool browser swaps the screenshot, like switching tabs in the app.
(function () {
  var tabs = document.querySelectorAll('.tool-tabs [role="tab"]');
  if (!tabs.length) return;
  var shot = document.getElementById('tool-shot');
  var text = document.getElementById('tool-text');
  var link = document.getElementById('tool-link');
  var latest = 0;
  var still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function select(tab) {
    tabs.forEach(function (t) { t.setAttribute('aria-selected', t === tab ? 'true' : 'false'); t.tabIndex = t === tab ? 0 : -1; });
    var name = tab.textContent.trim();
    var src = 'assets/screens/' + tab.dataset.shot + '.png';
    var view = shot.closest('.tool-view');
    var ticket = ++latest;
    // Fade out, swap once the new picture has loaded, fade back in.
    var next = new Image();
    var faded = new Promise(function (done) { setTimeout(done, still ? 0 : 280); });
    var loaded = new Promise(function (done) { next.onload = next.onerror = done; });
    next.src = src;
    view.classList.add('swapping');
    Promise.all([faded, loaded]).then(function () {
      if (ticket !== latest) return;
      shot.src = src;
      shot.alt = 'The ' + name + ' tab in p2i';
      text.textContent = tab.dataset.text;
      link.textContent = 'How to use ' + name;
      link.href = 'manual.html#' + tab.dataset.anchor;
      view.classList.remove('swapping');
    });
  }
  tabs.forEach(function (tab, i) {
    tab.tabIndex = tab.getAttribute('aria-selected') === 'true' ? 0 : -1;
    tab.addEventListener('click', function () { select(tab); });
    tab.addEventListener('keydown', function (e) {
      var step = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key];
      if (!step) return;
      e.preventDefault();
      var next = tabs[(i + step + tabs.length) % tabs.length];
      next.focus(); select(next);
    });
  });
})();

// Home page: name the visitor's system on the download button and in the table.
(function () {
  var button = document.getElementById('download');
  if (!button) return;
  var p = (navigator.userAgentData && navigator.userAgentData.platform || navigator.platform || '').toLowerCase();
  var os = p.indexOf('win') > -1 ? 'windows' : p.indexOf('mac') > -1 ? 'mac' : p.indexOf('linux') > -1 ? 'linux' : '';
  var label = { windows: 'Windows', mac: 'macOS', linux: 'Linux' }[os];
  if (!label) return;
  button.textContent = 'Download for ' + label;
  var row = document.querySelector('.install tr[data-os="' + os + '"]');
  if (row) row.classList.add('yours');
})();

// Manual: build the contents list from the headings and mark the current section.
(function () {
  var list = document.getElementById('contents-list');
  if (!list) return;
  var slug = function (s) { return s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, ''); };
  var heads = document.querySelectorAll('.prose h2');
  var links = [];
  heads.forEach(function (h) {
    if (!h.id) h.id = slug(h.textContent);
    var li = document.createElement('li');
    var a = document.createElement('a');
    a.href = '#' + h.id; a.textContent = h.textContent;
    li.appendChild(a); list.appendChild(li); links.push(a);
  });
  var toggle = document.querySelector('.contents-toggle');
  toggle.addEventListener('click', function () {
    var open = toggle.getAttribute('aria-expanded') === 'true';
    toggle.setAttribute('aria-expanded', open ? 'false' : 'true');
  });
  list.addEventListener('click', function () { toggle.setAttribute('aria-expanded', 'false'); });
  if ('IntersectionObserver' in window) {
    var seen = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        links.forEach(function (a) { a.classList.toggle('here', a.hash === '#' + e.target.id); });
      });
    }, { rootMargin: '-10% 0px -80% 0px' });
    heads.forEach(function (h) { seen.observe(h); });
  }
})();
