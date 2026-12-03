/* Search palette on every page of pejcic.rs: press / or Ctrl+K (⌘K) and type.
   Fuzzy search over blog posts and over every code block in them (commands).
   ↑↓ / Ctrl+N Ctrl+P move · Enter opens · Shift+Enter copies the command · Ctrl/⌘+Enter opens in a new tab.
   Start the query with > to search commands only. */
(function () {
  var CSS = [
    '.pk-overlay{position:fixed;inset:0;z-index:1000;background:rgb(0 0 0/.6);backdrop-filter:blur(2px);display:flex;justify-content:center;align-items:flex-start;padding:10vh 1rem 1rem}',
    '.pk-overlay[hidden]{display:none}',
    '.pk{width:100%;max-width:44rem;background:#111;border:1px solid rgb(60 60 60);border-radius:.6rem;box-shadow:0 20px 60px rgb(0 0 0/.6);display:flex;flex-direction:column;max-height:75vh;overflow:hidden;font-family:Inter,system-ui,sans-serif;color:rgb(177 177 177)}',
    '.pk-in{display:flex;align-items:center;gap:.6rem;padding:.8rem 1rem;border-bottom:1px solid rgb(50 50 50)}',
    '.pk-in input{flex:1;background:none;border:0;outline:0;color:rgb(234 234 234);font-size:1rem;font-family:inherit}',
    '.pk kbd{font:.7rem/1 MonoLisa,Monaco,"Source Code Pro",ui-monospace,monospace;padding:.2rem .4rem;border:1px solid rgb(70 70 70);border-radius:.25rem;color:rgb(150 150 150);background:rgb(30 30 30)}',
    '.pk-list{overflow-y:auto;padding:.3rem 0}',
    '.pk-group{font-size:.7rem;text-transform:uppercase;letter-spacing:.06em;color:rgb(120 120 120);padding:.6rem 1rem .3rem}',
    '.pk-item{display:block;padding:.5rem 1rem;cursor:pointer;border-left:2px solid transparent;text-decoration:none;color:inherit}',
    '.pk-item.on{background:rgb(28 28 30);border-left-color:rgb(99 102 241)}',
    '.pk-t{color:rgb(234 234 234);font-size:.92rem}',
    '.pk-d{font-size:.78rem;color:rgb(130 130 130);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;margin-top:.15rem}',
    '.pk-code{font:.8rem/1.5 MonoLisa,Monaco,"Source Code Pro",ui-monospace,monospace;color:rgb(220 220 220);white-space:pre;overflow:hidden;text-overflow:ellipsis;background:#0b0b0b;border:1px solid rgb(45 45 45);border-radius:.3rem;padding:.35rem .55rem;margin-top:.3rem}',
    '.pk-code .ctx{color:rgb(110 110 110)}',
    '.pk mark{background:rgb(99 102 241/.35);color:inherit;border-radius:.15rem}',
    '.pk-empty{padding:1rem;font-size:.85rem;color:rgb(130 130 130)}',
    '.pk-foot{display:flex;flex-wrap:wrap;gap:.4rem 1rem;padding:.55rem 1rem;border-top:1px solid rgb(50 50 50);font-size:.72rem;color:rgb(120 120 120)}',
    '.pk-toast{position:fixed;left:50%;bottom:2rem;transform:translateX(-50%);z-index:1001;background:rgb(99 102 241);color:#fff;font-size:.85rem;padding:.45rem .9rem;border-radius:.4rem}'
  ].join('');

  var overlay, input, list, posts, snips, loading, items = [], sel = 0, timer;

  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return '&#' + c.charCodeAt(0) + ';'; }); }

  function load() {
    if (!loading) {
      loading = Promise.all([
        fetch('/blog/search.json').then(function (r) { return r.json(); }),
        fetch('/blog/snippets.json').then(function (r) { return r.json(); })
      ]).then(function (d) {
        posts = d[0].map(function (p) { return { p: p, t: p.t.toLowerCase(), r: (p.d + ' ' + p.c + ' ' + p.k).toLowerCase() }; });
        snips = d[1].map(function (s) { return { s: s, x: s.x.toLowerCase(), t: s.t.toLowerCase() }; });
      });
    }
    return loading;
  }

  // Score one query word against a lowercase text: a substring hit scores high (more at a word start),
  // otherwise the letters in order with small gaps ("sytmctl" finds "systemctl"); 0 = no match.
  function score(w, hay) {
    var i = hay.indexOf(w);
    if (i !== -1) return 10 + w.length * 2 + (i === 0 || /[^a-z0-9]/.test(hay.charAt(i - 1)) ? 6 : 0);
    if (w.length < 3) return 0;
    var best = 0;
    for (var st = hay.indexOf(w.charAt(0)); st !== -1; st = hay.indexOf(w.charAt(0), st + 1)) {
      var last = st, gaps = 0, k = 1;
      for (; k < w.length; k++) {
        var n = hay.indexOf(w.charAt(k), last + 1);
        if (n === -1 || n - last > 3) break;
        gaps += n - last - 1; last = n;
      }
      if (k === w.length) best = Math.max(best, w.length * 2 - gaps);
    }
    return best > 2 ? best : 0;
  }

  function search(q) {
    var cmdOnly = q.charAt(0) === '>';
    var words = q.replace(/^>/, '').toLowerCase().split(/\s+/).filter(Boolean);
    if (!words.length) return [];
    var out = [];
    if (!cmdOnly) {
      var ph = [];
      posts.forEach(function (e) {
        var s = 0;
        for (var i = 0; i < words.length; i++) {
          var a = score(words[i], e.t) * 3, b = score(words[i], e.r);
          if (!a && !b) return;
          s += Math.max(a, b);
        }
        ph.push({ kind: 'post', e: e, s: s });
      });
      ph.sort(function (a, b) { return b.s - a.s; });
      out = out.concat(ph.slice(0, 7));
    }
    var sh = [];
    snips.forEach(function (e) {
      var s = 0;
      for (var i = 0; i < words.length; i++) {
        var a = score(words[i], e.x), b = score(words[i], e.t);
        if (!a && !b) return;
        s += a * 2 + b;
      }
      // the line that matches best is the one shown (and the one whose words count most)
      var lines = e.s.x.split('\n'), bi = 0, bs = -1;
      for (var j = 0; j < lines.length && j < 400; j++) {
        var l = lines[j].toLowerCase(), ls = 0;
        for (var k = 0; k < words.length; k++) ls += score(words[k], l);
        if (ls > bs) { bs = ls; bi = j; }
      }
      sh.push({ kind: 'cmd', e: e, s: s + bs * 2 - Math.min(lines.length, 40) / 10, line: bi, lines: lines });
    });
    sh.sort(function (a, b) { return b.s - a.s; });
    // the same line twice in one post (a command repeated in two blocks) is shown once
    var seen = {};
    sh = sh.filter(function (h) {
      var key = h.e.s.t + '\n' + h.lines[h.line].trim();
      return seen[key] ? false : (seen[key] = true);
    });
    return out.concat(sh.slice(0, cmdOnly ? 30 : 15));
  }

  function mark(text, words) {
    var h = esc(text);
    words.forEach(function (w) {
      if (w.length < 2) return;
      var ew = esc(w).replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
      h = h.replace(new RegExp('(' + ew + ')(?![^<]*>)', 'gi'), '<mark>$1</mark>');
    });
    return h;
  }

  function render() {
    var q = input.value.trim();
    if (!q || q === '>') {
      items = [];
      list.innerHTML = '<div class="pk-empty">Search ' + (posts ? posts.length + ' posts and ' + snips.length + ' code snippets' : 'posts and commands') +
        '. Typos are fine: <code>sytmctl</code> finds <code>systemctl</code>. Start with <kbd>&gt;</kbd> to search commands only.</div>';
      return;
    }
    items = search(q);
    sel = 0;
    var words = q.replace(/^>/, '').split(/\s+/).filter(Boolean), html = '', group = '';
    items.forEach(function (it, i) {
      var g = it.kind === 'post' ? 'Posts' : 'Commands';
      if (g !== group) { html += '<div class="pk-group">' + g + '</div>'; group = g; }
      if (it.kind === 'post') {
        html += '<a class="pk-item" role="option" data-i="' + i + '" href="' + esc(it.e.p.u) + '"><div class="pk-t">' + mark(it.e.p.t, words) +
          '</div><div class="pk-d">' + esc([it.e.p.c, it.e.p.d].filter(Boolean).join(' · ')) + '</div></a>';
      } else {
        var L = it.lines, a = Math.max(0, it.line - 1), b = Math.min(L.length, it.line + 2), code = '';
        for (var j = a; j < b; j++) code += (j === it.line ? mark(L[j], words) : '<span class="ctx">' + esc(L[j]) + '</span>') + (j < b - 1 ? '\n' : '');
        html += '<a class="pk-item" role="option" data-i="' + i + '" href="' + esc(it.e.s.u) + '"><div class="pk-d">' + esc(it.e.s.t) +
          '</div><div class="pk-code">' + code + '</div></a>';
      }
    });
    list.innerHTML = html || '<div class="pk-empty">Nothing found for “' + esc(q) + '”.</div>';
    highlight();
  }

  function highlight() {
    var els = list.querySelectorAll('.pk-item');
    els.forEach(function (el, i) { el.classList.toggle('on', i === sel); el.setAttribute('aria-selected', i === sel); });
    if (els[sel]) els[sel].scrollIntoView({ block: 'nearest' });
  }

  function toast(msg) {
    var t = document.createElement('div');
    t.className = 'pk-toast'; t.textContent = msg;
    document.body.appendChild(t);
    setTimeout(function () { t.remove(); }, 1400);
  }

  function copy(it) {
    var text = it.kind === 'cmd' ? it.e.s.x : location.origin + it.e.p.u;
    navigator.clipboard.writeText(text).then(function () {
      toast(it.kind === 'cmd' ? 'Command copied' : 'Link copied');
      close();
    });
  }

  function go(it, newTab) {
    var u = it.kind === 'post' ? it.e.p.u : it.e.s.u;
    if (newTab) { window.open(u, '_blank', 'noopener'); return; }
    close();
    location.href = u;
  }

  function build() {
    var st = document.createElement('style');
    st.textContent = CSS;
    document.head.appendChild(st);
    overlay = document.createElement('div');
    overlay.className = 'pk-overlay';
    overlay.hidden = true;
    overlay.innerHTML = '<div class="pk" role="dialog" aria-modal="true" aria-label="Search posts and commands">' +
      '<div class="pk-in"><input type="search" placeholder="Search posts and commands…" aria-label="Search" autocomplete="off" spellcheck="false" /><kbd>esc</kbd></div>' +
      '<div class="pk-list" role="listbox"></div>' +
      '<div class="pk-foot"><span><kbd>↑</kbd> <kbd>↓</kbd> move</span><span><kbd>↵</kbd> open</span><span><kbd>⇧</kbd><kbd>↵</kbd> copy command</span>' +
      '<span><kbd>Ctrl</kbd><kbd>↵</kbd> new tab</span><span><kbd>&gt;</kbd> commands only</span></div></div>';
    document.body.appendChild(overlay);
    input = overlay.querySelector('input');
    list = overlay.querySelector('.pk-list');
    overlay.addEventListener('mousedown', function (e) { if (e.target === overlay) close(); });
    input.addEventListener('input', function () { clearTimeout(timer); timer = setTimeout(function () { load().then(render); }, 60); });
    input.addEventListener('keydown', function (e) {
      var n = items.length;
      if (e.key === 'ArrowDown' || (e.ctrlKey && e.key === 'n') || (e.key === 'Tab' && !e.shiftKey)) { if (n) { sel = (sel + 1) % n; highlight(); } e.preventDefault(); }
      else if (e.key === 'ArrowUp' || (e.ctrlKey && e.key === 'p') || (e.key === 'Tab' && e.shiftKey)) { if (n) { sel = (sel - 1 + n) % n; highlight(); } e.preventDefault(); }
      else if (e.key === 'Enter' && items[sel]) {
        e.preventDefault();
        if (e.shiftKey) copy(items[sel]); else go(items[sel], e.ctrlKey || e.metaKey);
      }
    });
    list.addEventListener('mousemove', function (e) {
      var el = e.target.closest('.pk-item');
      if (el && +el.dataset.i !== sel) { sel = +el.dataset.i; highlight(); }
    });
    list.addEventListener('click', function (e) {
      var el = e.target.closest('.pk-item');
      if (!el || e.ctrlKey || e.metaKey || e.shiftKey || e.button) return;
      e.preventDefault();
      go(items[+el.dataset.i]);
    });
  }

  function open(q) {
    if (!overlay) build();
    overlay.hidden = false;
    document.documentElement.style.overflow = 'hidden';
    if (typeof q === 'string') input.value = q;
    input.focus();
    input.select();
    load().then(render);
  }

  function close() {
    if (!overlay || overlay.hidden) return;
    overlay.hidden = true;
    document.documentElement.style.overflow = '';
  }

  function typing(el) {
    return el && (el.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(el.tagName));
  }

  document.addEventListener('keydown', function (e) {
    var isOpen = overlay && !overlay.hidden;
    if ((e.ctrlKey || e.metaKey) && !e.altKey && e.key.toLowerCase() === 'k') {
      e.preventDefault();
      if (isOpen) close(); else open();
    } else if (isOpen && e.key === 'Escape') {
      e.preventDefault();
      close();
    } else if (!isOpen && e.key === '/' && !e.ctrlKey && !e.metaKey && !e.altKey && !typing(e.target)) {
      e.preventDefault();
      open();
    }
  });

  // pejcic.rs/?s=query or /blog/?s=query opens the palette with that query (handy as a browser search keyword)
  var s = new URLSearchParams(location.search).get('s');
  if (s) open(s);

  window.pejcicSearch = open;
})();
