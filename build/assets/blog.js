(function () {
  var EXT = '<svg class="ext-icon" xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" viewBox="0 0 1024 1024" fill="currentColor" aria-hidden="true"><path d="M768 256H353.6a32 32 0 1 1 0-64H800a32 32 0 0 1 32 32v448a32 32 0 0 1-64 0z"/><path d="M777.3 201.3a32 32 0 0 1 45.4 45.4l-544 544a32 32 0 0 1-45.4-45.4z"/></svg>';

  // Rotating tagline, same list as the old blog. The SEO text stays in the HTML.
  var taglines = [
    'tail -f thoughts >> blog',
    'Eating knowledge, sharing thoughts',
    'admin, dev, curmudgeon.',
    'Jesus saves!  You better make backups.',
    'SysAdmin <a href="https://xkcd.com/148/">wobsite</a>',
    'Instant Sysadmin just add caffeine',
    'Look ma, no code!',
    'There&#39;s no place like 127.0.0.1',
    'It&#39;s JSON all the way down',
    'I also blog on <a href="https://wpxss.com">WPXSS.com</a>',
    'because you can&#39;t resist a good .php?id='
  ];
  document.querySelectorAll('.site-description').forEach(function (el) {
    el.innerHTML = taglines[Math.floor(Math.random() * taglines.length)];
  });

  var wide = window.matchMedia('(min-width: 1280px)');
  var rails = [];

  /* ---------- per-article features (also run for posts loaded by infinite scroll) ---------- */

  function oldNotice(post) {
    var pub = new Date(post.getAttribute('data-published'));
    var years = (Date.now() - pub.getTime()) / (365.25 * 24 * 3600 * 1000);
    if (!(years >= 3)) return;
    // a post refreshed in the last 3 years is not outdated
    var upd = new Date(post.getAttribute('data-updated'));
    if ((Date.now() - upd.getTime()) / (365.25 * 24 * 3600 * 1000) < 3) return;
    var when = pub.toLocaleDateString('en-US', { month: 'long', year: 'numeric' });
    var edit = post.getAttribute('data-edit');
    var note = document.createElement('aside');
    note.className = 'old-notice';
    note.setAttribute('role', 'note');
    note.innerHTML = '<p><strong>Written in ' + when + '</strong> (' + Math.floor(years) + ' years ago). It was accurate then, ' +
      'but software, paths and defaults may have changed since. Check against the current documentation before running it on a production server.</p>' +
      (edit ? '<p>Found something outdated? <a href="' + edit + '" target="_blank" rel="noopener">Suggest an edit on GitHub' + EXT + '</a> so the post can be refreshed.</p>' : '');
    var body = post.querySelector('.post-body');
    if (body) body.insertBefore(note, body.firstChild);
  }

  function copyButtons(root) {
    root.querySelectorAll('.prose pre').forEach(function (pre) {
      var b = document.createElement('button');
      b.type = 'button';
      b.className = 'copy';
      b.textContent = 'copy';
      b.addEventListener('click', function () {
        var text = (pre.querySelector('code') || pre).innerText;
        navigator.clipboard.writeText(text).then(function () {
          b.textContent = 'copied';
          setTimeout(function () { b.textContent = 'copy'; }, 1500);
        });
      });
      // The button lives in a wrapper that does not scroll, so it stays at the
      // right edge while a long line is scrolled sideways inside the <pre>.
      var wrap = document.createElement('div');
      wrap.className = 'code-block';
      pre.parentNode.insertBefore(wrap, pre);
      wrap.appendChild(pre);
      wrap.appendChild(b);
    });
  }

  // Table of contents: one SVG rail (h3 entries step right) and an accent segment
  // that slides along it, through the slanted joints, to the section in view.
  function makeRail(post) {
    var toc = post.querySelector('.toc-wrap .toc');
    if (!toc) return;
    var links = Array.prototype.slice.call(toc.querySelectorAll('a[href^="#"]'));
    if (!links.length) return;
    var r = {
      toc: toc, list: toc.querySelector('ol'), links: links, svg: null, bar: null, segs: [], total: 0, current: -1,
      heads: links.map(function (a) { return post.querySelector('[id="' + decodeURIComponent(a.getAttribute('href').slice(1)) + '"]'); })
    };
    rails.push(r);
    buildRail(r);
    updateRail(r);
  }

  function buildRail(r) {
    var NS = 'http://www.w3.org/2000/svg';
    if (r.svg) { r.svg.remove(); r.svg = null; r.toc.classList.remove('has-rail'); }
    if (!wide.matches) return;
    var d = '', len = 0, prev = null;
    r.segs = [];
    r.links.forEach(function (a) {
      var li = a.parentNode, x = li.classList.contains('l3') ? 17 : 1;
      var top = li.offsetTop, bottom = top + a.offsetHeight;
      if (!prev) d = 'M' + x + ' ' + top;
      else if (prev.x !== x) { d += ' L' + x + ' ' + top; len += Math.hypot(x - prev.x, top - prev.bottom); }
      else { d += ' V' + top; len += top - prev.bottom; }
      var start = len;
      d += ' V' + bottom; len += bottom - top;
      r.segs.push([start, len]);
      prev = { x: x, bottom: bottom };
    });
    r.total = len;
    r.svg = document.createElementNS(NS, 'svg');
    r.svg.setAttribute('class', 'toc-rail');
    r.svg.setAttribute('width', '20');
    r.svg.style.height = '100%';
    r.svg.setAttribute('aria-hidden', 'true');
    var base = document.createElementNS(NS, 'path');
    base.setAttribute('d', d);
    base.setAttribute('class', 'rail-base');
    r.bar = document.createElementNS(NS, 'path');
    r.bar.setAttribute('d', d);
    r.bar.setAttribute('class', 'rail-active');
    r.svg.appendChild(base);
    r.svg.appendChild(r.bar);
    r.list.appendChild(r.svg);
    r.toc.classList.add('has-rail');
    var keep = r.current; r.current = -1; moveBar(r, keep < 0 ? 0 : keep, true);
  }

  function moveBar(r, i, instant) {
    if (!r.bar || i === r.current) return;
    r.current = i;
    var s = r.segs[i];
    if (instant) r.bar.style.transition = 'none';
    r.bar.style.strokeDasharray = (s[1] - s[0]) + ' ' + (r.total + 50);
    r.bar.style.strokeDashoffset = String(-s[0]);
    if (instant) { r.bar.getBoundingClientRect(); r.bar.style.transition = ''; }
  }

  function updateRail(r) {
    var idx = 0;
    r.heads.forEach(function (h, i) { if (h && h.getBoundingClientRect().top < 140) idx = i; });
    r.links.forEach(function (a, i) { a.classList.toggle('active', i === idx); });
    if (r.svg) moveBar(r, idx); else r.current = idx;
  }

  // Live demo in the /cdn-cgi/trace post: the visitor's own values in the text and their flag in the title.
  // Without the Cloudflare proxy the path is a 404 and the block stays hidden.
  function traceDemo(post) {
    var box = post.querySelector('.cf-live');
    if (!box) return;
    fetch('/cdn-cgi/trace', { cache: 'no-store' }).then(function (r) { return r.ok ? r.text() : ''; }).then(function (txt) {
      var v = {};
      txt.split('\n').forEach(function (l) { var i = l.indexOf('='); if (i > 0) v[l.slice(0, i)] = l.slice(i + 1); });
      if (!/^[A-Z][A-Z0-9]$/.test(v.loc || '')) return;
      var known = /^[A-Z]{2}$/.test(v.loc) && v.loc !== 'XX', name = v.loc, flag = '';
      if (known) {
        try { name = new Intl.DisplayNames(['en'], { type: 'region' }).of(v.loc) || v.loc; } catch (e) { /* keep the code */ }
        flag = String.fromCodePoint(127397 + v.loc.charCodeAt(0), 127397 + v.loc.charCodeAt(1));
      }
      function flagEl() {
        var s = document.createElement('span');
        s.className = 'cf-flag';
        s.setAttribute('role', 'img');
        s.setAttribute('aria-label', name);
        s.textContent = flag;
        return s;
      }
      var p = document.createElement('p'), b = document.createElement('strong');
      p.append('This is your own answer, read live from this website. ');
      if (known) {
        b.textContent = name;
        p.append('You are visiting from ', b, ' ', flagEl(), ', and the same flag is now in the title:');
        var h1 = post.querySelector('h1');
        if (h1) h1.append(' ', flagEl());
      } else {
        p.append(v.loc === 'T1' ? 'You are using Tor, so there is no country:' : 'Cloudflare doesn\'t know your country:');
      }
      var pre = document.createElement('pre'), code = document.createElement('code');
      code.textContent = ['h', 'ip', 'visit_scheme', 'colo', 'http', 'loc', 'tls'].filter(function (k) { return v[k]; })
        .map(function (k) { return k + '=' + v[k]; }).join('\n');
      pre.appendChild(code);
      box.append(p, pre);
      box.hidden = false;
      rails.forEach(function (r) { updateRail(r); });
    }).catch(function () { /* blocked or offline: no demo */ });
  }

  function initPost(post) {
    traceDemo(post);
    if (post.getAttribute('data-published')) oldNotice(post);
    copyButtons(post);
    makeRail(post);
  }

  /* ---------- infinite loading: the next post is appended when the reader reaches the end ---------- */

  var main = document.querySelector('.blog-main');
  var posts = Array.prototype.slice.call(document.querySelectorAll('article.post'));
  posts.forEach(initPost);

  var loading = false, loaded = 0, MAX = 15, sentinel = null, loadObserver = null, seen = {};
  if (posts[0]) seen[posts[0].getAttribute('data-url')] = true;

  var order = null, skip = null;
  // a post that cannot be loaded (e.g. blocked by a firewall rule) is skipped: take the next older one from the search index
  function after(url) {
    if (!order) order = fetch('/blog/search.json').then(function (r) { return r.json(); }).then(function (all) { return all.map(function (p) { return p.u; }); });
    return order.then(function (urls) { var i = urls.indexOf(url); return i >= 0 && i + 1 < urls.length ? urls[i + 1] : null; });
  }

  function loadNext() {
    var last = posts[posts.length - 1];
    var next = skip || (last && last.getAttribute('data-next'));
    if (loading || !next || seen[next] || loaded >= MAX) return;
    loading = true;
    skip = null;
    fetch(next, { credentials: 'same-origin' }).then(function (r) {
      if (r.ok) return r.text();
      seen[next] = true;
      return after(next).then(function (u) { skip = u; return Promise.reject(r.status); });
    }).then(function (text) {
      var doc = new DOMParser().parseFromString(text, 'text/html');
      var art = doc.querySelector('article.post');
      if (!art) return;
      seen[next] = true;
      loaded++;
      var sep = document.createElement('div');
      sep.className = 'next-post-sep';
      sep.innerHTML = '<span>Next post</span>';
      art = document.importNode(art, true);
      // the author never changes: the first post's card moves along (blog:postview) instead of a new one
      art.querySelectorAll('.side-author').forEach(function (c) { c.remove(); });
      main.insertBefore(sep, sentinel);
      main.insertBefore(art, sentinel);
      posts.push(art);
      initPost(art);
      watchHeader(art);
      document.dispatchEvent(new CustomEvent('blog:postloaded', { detail: { url: next, title: art.getAttribute('data-title') } }));
    }).catch(function () {}).then(function () {
      loading = false;
      // the sentinel may still be in range after a short post: check again instead of waiting for a change
      if (loadObserver && sentinel) { loadObserver.unobserve(sentinel); loadObserver.observe(sentinel); }
    });
  }

  // URL and title follow the post being read
  var urlObserver = 'IntersectionObserver' in window ? new IntersectionObserver(function () {
    var current = posts[0];
    posts.forEach(function (p) { if (p.getBoundingClientRect().top < window.innerHeight * 0.35) current = p; });
    var url = current.getAttribute('data-url'), title = current.getAttribute('data-title');
    if (url && location.pathname !== url) {
      if (title) document.title = title;
      history.replaceState({ infinite: true }, '', url);
      document.dispatchEvent(new CustomEvent('blog:postview', { detail: { url: url, title: title } }));
      if (window.gtag) gtag('event', 'page_view', { page_location: location.href, page_path: url, page_title: document.title });
    }
  }, { rootMargin: '0px 0px -60% 0px', threshold: [0, 1] }) : null;

  function watchHeader(art) { if (urlObserver) { urlObserver.observe(art); urlObserver.observe(art.querySelector('header')); } }

  if (posts.length && posts[0].getAttribute('data-next') && 'IntersectionObserver' in window) {
    // related posts and author box of the first post stay; later posts are appended below them
    sentinel = document.createElement('div');
    sentinel.className = 'infinite-sentinel';
    main.appendChild(sentinel);
    posts.forEach(watchHeader);
    loadObserver = new IntersectionObserver(function (entries) {
      if (entries.some(function (en) { return en.isIntersecting; })) loadNext();
    }, { rootMargin: '0px 0px 1200px 0px' });
    loadObserver.observe(sentinel);
  }

  /* ---------- scroll / resize ---------- */

  // sidebar "Written by" card: full at the top of the post, compact once the reader scrolls into it
  // With infinite loading there is one card: it moves into the sidebar of the post being read, and stays compact there.
  function compactAuthors() {
    document.querySelectorAll('.side-author').forEach(function (c) {
      var body = c.closest('.post-body');
      if (body) c.classList.toggle('compact', c.closest('article.post') !== posts[0] || body.getBoundingClientRect().top < 40);
    });
  }
  compactAuthors();
  document.addEventListener('blog:postview', function (ev) {
    var card = document.querySelector('.side-author');
    var target = posts.filter(function (p) { return p.getAttribute('data-url') === ev.detail.url; })[0];
    var side = target && target.querySelector('.toc-wrap .side');
    if (!card || !side || side.contains(card)) return;
    side.insertBefore(card, side.firstChild);
    compactAuthors();
    rails.forEach(function (r) { buildRail(r); updateRail(r); });
  });

  // Top bar on posts (wide screens): the title of the post being read, once its own h1 is out of view,
  // and a reading-progress line for that post. Follows infinite loading.
  var topNav = posts.length && posts[0].getAttribute('data-published') && document.querySelector('body > nav, nav.fixed');
  var navTitle = null, navBar = null;
  if (topNav && topNav.children.length >= 2) {
    navTitle = document.createElement('a');
    navTitle.className = 'nav-post-title';
    navTitle.href = '#';
    navTitle.setAttribute('aria-hidden', 'true');
    navTitle.tabIndex = -1;
    navTitle.addEventListener('click', function (ev) {
      ev.preventDefault();
      var p = navTitle._post;
      if (p) p.scrollIntoView({ behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
    });
    topNav.insertBefore(navTitle, topNav.lastElementChild);
    navBar = document.createElement('div');
    navBar.className = 'nav-progress';
    navBar.innerHTML = '<span></span>';
    topNav.appendChild(navBar);
  }
  function updateNav() {
    if (!navTitle || !wide.matches) return;
    var navH = topNav.getBoundingClientRect().bottom, current = posts[0];
    posts.forEach(function (p) { if (p.getBoundingClientRect().top < window.innerHeight * 0.35) current = p; });
    if (navTitle._post !== current) {
      navTitle._post = current;
      var h1 = current.querySelector('h1');
      navTitle.textContent = h1 ? h1.textContent : '';
      navTitle.title = navTitle.textContent;
    }
    var h = current.querySelector('h1'), r = current.getBoundingClientRect();
    // left-aligned with the post; ends 2rem before the menu
    var navR = topNav.getBoundingClientRect(), menu = topNav.querySelector('.nav-post-title + *');
    var logo = navTitle.previousElementSibling;
    var left = Math.max(r.left - navR.left, logo ? logo.getBoundingClientRect().right - navR.left + 32 : 0), right = (menu ? menu.getBoundingClientRect().left : navR.right) - navR.left - 32;
    navTitle.style.left = left + 'px';
    navTitle.style.maxWidth = Math.max(0, right - left) + 'px';
    var show = h && h.getBoundingClientRect().bottom < navH;
    navTitle.classList.toggle('show', !!show);
    navBar.classList.toggle('show', !!show);
    var p = (navH - r.top) / Math.max(1, r.height - window.innerHeight + navH);
    navBar.firstChild.style.transform = 'scaleX(' + Math.min(1, Math.max(0, p)) + ')';
  }
  updateNav();

  var ticking = false;
  window.addEventListener('scroll', function () {
    if (ticking) return;
    ticking = true;
    window.requestAnimationFrame(function () { ticking = false; rails.forEach(updateRail); compactAuthors(); updateNav(); });
  }, { passive: true });
  var rebuild = function () { rails.forEach(function (r) { buildRail(r); updateRail(r); }); updateNav(); };
  window.addEventListener('resize', rebuild);
  if (wide.addEventListener) wide.addEventListener('change', rebuild);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(rebuild);

  /* ---------- search on the blog home ---------- */

  var input = document.getElementById('blog-search');
  var list = document.getElementById('post-list');
  if (!input || !list) return;
  var original = list.innerHTML, pager = document.querySelector('.pager'), index = null, timer;
  function esc(s) { return s.replace(/[&<>"']/g, function (c) { return '&#' + c.charCodeAt(0) + ';'; }); }
  function load() {
    if (!index) index = fetch('/blog/search.json').then(function (r) { return r.json(); });
    return index;
  }
  // keep the query in the address bar (/blog/?search=...), so a search can be shared, reloaded or returned to with Back
  function syncUrl(q) {
    var u = new URL(location.href);
    u.searchParams.delete('q');
    if (q) u.searchParams.set('search', q); else u.searchParams.delete('search');
    if (u.href !== location.href) history.replaceState(history.state, '', u.href);
  }
  function run() {
    var q = input.value.trim().toLowerCase();
    syncUrl(q.length < 2 ? '' : input.value.trim());
    if (q.length < 2) { list.innerHTML = original; if (pager) pager.style.display = ''; return; }
    load().then(function (all) {
      var words = q.split(/\s+/);
      var hits = all.map(function (p) {
        var t = p.t.toLowerCase(), txt = t + ' ' + p.d.toLowerCase() + ' ' + p.c.toLowerCase() + ' ' + p.k.toLowerCase(), s = 0;
        for (var i = 0; i < words.length; i++) {
          if (txt.indexOf(words[i]) === -1) return null;
          s += t.indexOf(words[i]) !== -1 ? 3 : 1;
        }
        return { p: p, s: s };
      }).filter(Boolean).sort(function (a, b) { return b.s - a.s; }).slice(0, 40);
      if (pager) pager.style.display = 'none';
      list.innerHTML = hits.length ? hits.map(function (h) {
        return '<article class="post-card"><h2><a href="' + esc(h.p.u) + '">' + esc(h.p.t) + '</a></h2>' +
          '<div class="meta">' + esc(h.p.c) + '</div><p>' + esc(h.p.d) + '</p></article>';
      }).join('') : '<p class="no-results">Nothing found for “' + esc(q) + '”.</p>';
    });
  }
  input.addEventListener('focus', load, { once: true });
  input.addEventListener('input', function () { clearTimeout(timer); timer = setTimeout(run, 120); });
  // ?q= is what the form on the 404 page sends
  var params = new URLSearchParams(location.search), q = params.get('search') || params.get('q');
  if (q) { input.value = q; run(); }
})();
