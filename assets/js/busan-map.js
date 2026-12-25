/* Go2Busan curated map (/guides/busan-map/).
 * Uses the free Google Maps Embed API only, and only after the visitor asks to
 * load it. Without a configured key the page stays a filterable list with
 * Google Maps links, so nothing breaks.
 * Visitors can also save places (kept in localStorage on this device), open a
 * Google Maps route through the saved places in the order they were saved, and
 * share the current filter in the page address (#area=...&cat=...).
 */
(function () {
  'use strict';
  var root = document.querySelector('[data-map-panel]');
  if (!root) return;

  var pageLang = (document.documentElement.getAttribute('lang') || 'en').toLowerCase();
  var isJapanese = pageLang.indexOf('ja') === 0;
  var isTraditionalChinese = pageLang.indexOf('zh-tw') === 0 || pageLang.indexOf('zh-hant') === 0;
  var T = isJapanese
    ? {
        lang: 'ja',
        frameTitle: '選択した釜山の場所のGoogleマップ',
        unavailable: '現在、インタラクティブマップを利用できません。各スポットのリンクからGoogleマップを開けます。',
        busan: '釜山',
        one: 'か所',
        many: 'か所',
        saveBtn: '保存',
        savedBtn: '保存済み ✓',
        savedCount: '保存した場所：{n}',
        savedOnly: '保存した場所だけ表示（{n}）',
        clearBtn: 'クリア',
        savedHint: '各場所の「保存」を押すと、この端末にだけ保存されます。',
        savedEmpty: 'まだ保存した場所がありません。各場所の「保存」を押して追加してください。',
        savedEmptyFilter: 'この絞り込みに合う保存済みの場所はありません。「すべてのエリア」や「すべての種類」を試すか、「保存した場所だけ表示」を解除してください。',
        emptyFilter: '両方の条件に合う場所はありません。「すべてのエリア」または「すべての種類」を試してください。',
        routeLimit: 'Googleマップの経由地は11か所までなので、保存した{n}か所のうち最初の11か所でルートを作ります。',
        shareBtn: 'この表示のリンクをコピー',
        copied: 'リンクをコピーしました',
        copyFail: 'コピーできませんでした。アドレスバーのURLをコピーしてください。'
      }
    : (isTraditionalChinese
      ? {
          lang: 'zh-TW',
          frameTitle: '所選釜山地點的 Google 地圖',
          unavailable: '互動地圖目前無法使用。您仍可透過下方各地點連結開啟 Google 地圖。',
          busan: '釜山',
          one: ' 個地點',
          many: ' 個地點',
          saveBtn: '收藏',
          savedBtn: '已收藏 ✓',
          savedCount: '收藏的地點：{n}',
          savedOnly: '只顯示收藏的地點（{n}）',
          clearBtn: '清除',
          savedHint: '點選地點的「收藏」即可加入清單（只儲存在這台裝置）。',
          savedEmpty: '還沒有收藏任何地點。點選地點的「收藏」即可加入清單。',
          savedEmptyFilter: '沒有符合此篩選條件的收藏地點。請試試「所有地區」或「所有類型」，或關閉「只顯示收藏的地點」。',
          emptyFilter: '沒有同時符合兩個條件的地點，請試試「所有地區」或「所有類型」。',
          routeLimit: 'Google 地圖最多可設定 11 個停靠點，因此路線會使用 {n} 個收藏地點中的前 11 個。',
          shareBtn: '複製這個檢視的連結',
          copied: '已複製連結',
          copyFail: '無法複製，請改為複製網址列中的連結。'
        }
      : {
          lang: 'en',
          frameTitle: 'Google Map of the selected Busan place',
          unavailable: 'The interactive map is not available right now. Every place below still opens in Google Maps.',
          busan: 'Busan',
          one: ' place',
          many: ' places',
          saveBtn: 'Save',
          savedBtn: 'Saved ✓',
          savedCount: 'Saved places: {n}',
          savedOnly: 'Show saved only ({n})',
          clearBtn: 'Clear',
          savedHint: 'Tap “Save” on a place to add it to your list. Saved on this device only.',
          savedEmpty: 'You have not saved any places yet. Tap “Save” on a place to add it to your list.',
          savedEmptyFilter: 'No saved places match this filter. Try “All areas” or “All types”, or turn off “Show saved only”.',
          emptyFilter: 'No places match both filters. Try “All areas” or “All types”.',
          routeLimit: 'Google Maps takes up to 11 stops, so this route uses your first 11 of {n} saved places.',
          shareBtn: 'Copy link to this view',
          copied: 'Link copied',
          copyFail: 'Copy failed — copy the address bar instead.'
        });

  var meta = document.querySelector('meta[name="g2b-maps-embed-key"]');
  var key = meta ? (meta.getAttribute('content') || '').trim() : '';
  var hasKey = /^AIza[0-9A-Za-z_-]{35}$/.test(key);
  var placeholder = root.querySelector('[data-map-placeholder]');
  var status = root.querySelector('[data-map-status]');
  var loadBtn = root.querySelector('[data-map-load]');
  var note = root.querySelector('[data-map-note]');
  var current = root.querySelector('[data-map-current]');
  var places = Array.prototype.slice.call(document.querySelectorAll('.g2b-place'));
  var frame = null;
  var BUSAN = '35.1379,129.0756';

  function track(name, params) {
    try {
      if (typeof window.gtag === 'function') {
        window.gtag('event', name, Object.assign({ page_location: window.location.href }, params || {}));
      }
    } catch (e) { /* analytics is optional */ }
  }

  function embedUrl(query) {
    var base = 'https://www.google.com/maps/embed/v1/';
    var language = '&language=' + encodeURIComponent(T.lang) + '&region=KR';
    if (!query) {
      return base + 'view?key=' + encodeURIComponent(key) + '&center=' + BUSAN + '&zoom=11' + language;
    }
    return base + 'place?key=' + encodeURIComponent(key) + '&q=' + encodeURIComponent(query) + language;
  }

  function loadMap(query, label) {
    if (!hasKey || !placeholder || !current) return false;
    if (!frame) {
      frame = document.createElement('iframe');
      frame.className = 'g2b-map-frame';
      frame.title = T.frameTitle;
      frame.loading = 'lazy';
      frame.referrerPolicy = 'no-referrer-when-downgrade';
      frame.setAttribute('allowfullscreen', '');
      placeholder.replaceWith(frame);
      if (note) note.hidden = false;
      places.forEach(function (p) {
        var b = p.querySelector('[data-map-show]');
        if (b) b.hidden = false;
      });
    }
    frame.src = embedUrl(query);
    current.textContent = label || T.busan;
    return true;
  }

  if (hasKey && loadBtn) {
    loadBtn.hidden = false;
    loadBtn.addEventListener('click', function () {
      loadMap('', T.busan);
      track('map_load', { map_source: 'button' });
    });
  } else if (status) {
    status.textContent = T.unavailable;
  }

  places.forEach(function (p) {
    var show = p.querySelector('[data-map-show]');
    var heading = p.querySelector('h3');
    var name = heading ? (heading.firstChild && heading.firstChild.textContent || heading.textContent || '').trim() : '';
    if (show) {
      show.addEventListener('click', function () {
        if (!loadMap(p.getAttribute('data-query'), name)) return;
        places.forEach(function (o) { o.classList.toggle('is-selected', o === p); });
        track('map_place_select', { place_name: name, place_area: p.getAttribute('data-area') });
        if (window.matchMedia && window.matchMedia('(max-width: 899px)').matches) {
          root.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
      });
    }
    var dir = p.querySelector('[data-map-directions]');
    if (dir) dir.addEventListener('click', function () {
      track('map_directions_click', { place_name: name, place_area: p.getAttribute('data-area') });
    });
  });

  /* Saved places (this device only) */
  var SAVED_KEY = 'g2b-saved-places-v1';
  var ROUTE_LIMIT = 11; /* Google Maps directions URL: origin + up to 9 waypoints + destination */
  var saved = [];
  try {
    var stored = JSON.parse(window.localStorage.getItem(SAVED_KEY) || '[]');
    if (Array.isArray(stored)) {
      saved = stored.filter(function (id) { return typeof id === 'string' && /^place-\d+$/.test(id); });
    }
  } catch (e) { saved = []; }

  function persistSaved() {
    try { window.localStorage.setItem(SAVED_KEY, JSON.stringify(saved)); } catch (e) { /* storage blocked */ }
  }
  function placeName(p) {
    var heading = p.querySelector('h3');
    return heading ? ((heading.firstChild && heading.firstChild.textContent) || heading.textContent || '').trim() : '';
  }
  function savedPlaces() {
    return places.filter(function (p) { return saved.indexOf(p.id) >= 0; });
  }
  function routeUrl(list) {
    var qs = list.map(function (p) { return p.getAttribute('data-query') || ''; }).filter(Boolean);
    if (!qs.length) return '';
    var used = qs.slice(0, ROUTE_LIMIT);
    var base = 'https://www.google.com/maps/dir/?api=1';
    if (used.length === 1) return base + '&destination=' + encodeURIComponent(used[0]);
    var url = base + '&origin=' + encodeURIComponent(used[0]) + '&destination=' + encodeURIComponent(used[used.length - 1]);
    var mid = used.slice(1, -1);
    if (mid.length) url += '&waypoints=' + mid.map(encodeURIComponent).join('%7C');
    return url;
  }

  /* Filters */
  var area = 'all';
  var cat = 'all';
  var savedOnly = false;
  var count = document.querySelector('[data-map-count]');
  var empty = document.querySelector('[data-map-empty]');
  var savedCountEl = document.querySelector('[data-saved-count]');
  var savedOnlyBtn = document.querySelector('[data-saved-only]');
  var routeLink = document.querySelector('[data-saved-route]');
  var clearBtn = document.querySelector('[data-saved-clear]');
  var savedHint = document.querySelector('[data-saved-hint]');
  var savedNote = document.querySelector('[data-saved-note]');
  var shareBtn = document.querySelector('[data-map-share]');
  var shareStatus = document.querySelector('[data-map-share-status]');

  function updateHash() {
    try {
      var u = new URL(window.location.href);
      u.searchParams.delete('area');
      u.searchParams.delete('cat');
      var parts = [];
      if (area !== 'all') parts.push('area=' + area);
      if (cat !== 'all') parts.push('cat=' + cat);
      u.hash = parts.length ? '#' + parts.join('&') : '';
      window.history.replaceState(null, '', u.pathname + u.search + u.hash);
    } catch (e) { /* older browsers keep the plain URL */ }
  }

  function apply() {
    var n = 0;
    places.forEach(function (p) {
      var ok = (area === 'all' || p.getAttribute('data-area') === area) &&
        (cat === 'all' || p.getAttribute('data-cat') === cat) &&
        (!savedOnly || saved.indexOf(p.id) >= 0);
      p.hidden = !ok;
      if (ok) n++;
    });
    if (count) count.textContent = n + (n === 1 ? T.one : T.many);
    if (empty) {
      empty.textContent = savedOnly ? (saved.length ? T.savedEmptyFilter : T.savedEmpty) : T.emptyFilter;
      empty.hidden = n !== 0;
    }
    updateHash();
  }

  function updateSavedUI() {
    var n = 0;
    places.forEach(function (p) {
      var on = saved.indexOf(p.id) >= 0;
      if (on) n++;
      p.classList.toggle('is-saved', on);
      var b = p.querySelector('[data-place-save]');
      if (b) {
        b.textContent = on ? T.savedBtn : T.saveBtn;
        b.setAttribute('aria-pressed', on ? 'true' : 'false');
      }
    });
    if (savedOnly && n === 0) savedOnly = false;
    if (savedCountEl) savedCountEl.textContent = T.savedCount.replace('{n}', String(n));
    if (savedOnlyBtn) {
      savedOnlyBtn.disabled = n === 0;
      savedOnlyBtn.textContent = T.savedOnly.replace('{n}', String(n));
      savedOnlyBtn.setAttribute('aria-pressed', savedOnly ? 'true' : 'false');
      savedOnlyBtn.classList.toggle('is-active', savedOnly);
    }
    if (clearBtn) clearBtn.disabled = n === 0;
    if (savedHint) savedHint.hidden = n > 0;
    if (routeLink) {
      var list = savedPlaces();
      var url = routeUrl(list);
      if (url) routeLink.href = url;
      routeLink.hidden = !url;
    }
    if (savedNote) {
      var over = n > ROUTE_LIMIT;
      savedNote.textContent = over ? T.routeLimit.replace('{n}', String(n)) : '';
      savedNote.hidden = !over;
    }
    apply();
  }

  places.forEach(function (p) {
    var saveBtn = p.querySelector('[data-place-save]');
    if (!saveBtn) return;
    var name = placeName(p);
    saveBtn.setAttribute('aria-label', T.saveBtn + ': ' + name);
    saveBtn.addEventListener('click', function () {
      var i = saved.indexOf(p.id);
      if (i >= 0) saved.splice(i, 1); else saved.push(p.id);
      persistSaved();
      updateSavedUI();
      track('map_place_save', { place_name: name, place_area: p.getAttribute('data-area'), saved: i < 0 });
    });
  });

  if (savedOnlyBtn) savedOnlyBtn.addEventListener('click', function () {
    savedOnly = !savedOnly;
    track('map_saved_filter', { saved_only: savedOnly, saved_count: saved.length });
    updateSavedUI();
  });
  if (clearBtn) clearBtn.addEventListener('click', function () {
    saved = [];
    savedOnly = false;
    persistSaved();
    updateSavedUI();
    track('map_saved_clear');
  });
  if (routeLink) routeLink.addEventListener('click', function () {
    var list = savedPlaces();
    track('map_route_open', { saved_count: list.length, route_stops: Math.min(list.length, ROUTE_LIMIT) });
  });
  if (shareBtn) shareBtn.addEventListener('click', function () {
    var done = function (ok) {
      if (shareStatus) {
        shareStatus.textContent = ok ? T.copied : T.copyFail;
        shareStatus.hidden = false;
        clearTimeout(shareStatus.g2bT);
        shareStatus.g2bT = setTimeout(function () { shareStatus.hidden = true; }, 2600);
      }
      track('map_filter_share', { area: area, cat: cat, copied: ok });
    };
    try {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(window.location.href).then(function () { done(true); }, function () { done(false); });
      } else { done(false); }
    } catch (e) { done(false); }
  });

  function bind(attr, set) {
    var btns = Array.prototype.slice.call(document.querySelectorAll('[' + attr + ']'));
    btns.forEach(function (b) {
      b.addEventListener('click', function () {
        btns.forEach(function (o) {
          var on = o === b;
          o.classList.toggle('is-active', on);
          o.setAttribute('aria-pressed', on ? 'true' : 'false');
        });
        set(b.getAttribute(attr));
        apply();
      });
    });
  }
  bind('data-filter-area', function (v) { area = v; });
  bind('data-filter-cat', function (v) { cat = v; });

  /* Deep links such as /guides/busan-map/?area=nampo from the neighborhood hubs,
     and shared filter links such as /guides/busan-map/#area=nampo&cat=food */
  function pickFilter(params) {
    ['area', 'cat'].forEach(function (k) {
      var v = params.get(k);
      if (!v || !/^[a-z]+$/.test(v)) return;
      var b = document.querySelector('[data-filter-' + k + '="' + v + '"]');
      if (b) b.click();
    });
  }
  try {
    pickFilter(new URLSearchParams(window.location.search));
    if (window.location.hash.length > 1) pickFilter(new URLSearchParams(window.location.hash.replace(/^#/, '')));
  } catch (e) { /* older browsers: show all places */ }

  updateSavedUI();
})();
