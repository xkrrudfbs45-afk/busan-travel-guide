/* Go2Busan curated map (/guides/busan-map/).
 * Interactive pins use Leaflet (self-hosted in /assets/vendor/leaflet-1.9.4/) with
 * OpenStreetMap tiles: no API key, no paid service and no cookies from the map.
 * Without JavaScript, or if the tiles cannot load, the page stays a filterable
 * list with "Open in Google Maps" and "Directions" links, so nothing breaks.
 * Visitors can also save places (kept in localStorage on this device), open a
 * Google Maps route through the saved places in the order they were saved, and
 * share the current filter and selected place in the page address
 * (#area=...&cat=...&p=place-N).
 */
(function () {
  'use strict';
  var root = document.querySelector('[data-map-panel]');
  if (!root) return;

  var pageLang = (document.documentElement.getAttribute('lang') || 'en').toLowerCase();
  var isJapanese = pageLang.indexOf('ja') === 0;
  var isTraditionalChinese = pageLang.indexOf('zh-tw') === 0 || pageLang.indexOf('zh-hant') === 0;
  var isKorean = pageLang.indexOf('ko') === 0;
  var T = isKorean
    ? {
        lang: 'ko',
        frameTitle: '부산 장소를 표시한 인터랙티브 지도',
        unavailable: '지금은 인터랙티브 지도를 불러올 수 없습니다. 아래 각 장소에서 구글 지도를 열 수 있습니다.',
        busan: '부산',
        one: '곳',
        many: '곳',
        saveBtn: '저장',
        savedBtn: '저장됨 ✓',
        savedCount: '저장한 곳: {n}',
        savedOnly: '저장한 곳만 보기 ({n})',
        clearBtn: '비우기',
        savedHint: '장소의 ‘저장’을 누르면 이 기기에만 저장됩니다.',
        savedEmpty: '아직 저장한 곳이 없습니다. 장소의 ‘저장’을 눌러 추가하세요.',
        savedEmptyFilter: '이 조건에 맞는 저장한 곳이 없습니다. ‘전체 지역’이나 ‘전체 종류’를 누르거나 ‘저장한 곳만 보기’를 끄세요.',
        emptyFilter: '두 조건에 모두 맞는 곳이 없습니다. ‘전체 지역’이나 ‘전체 종류’를 눌러 보세요.',
        routeLimit: '구글 지도 경로는 최대 11곳까지라서, 저장한 {n}곳 중 처음 11곳으로 경로를 만듭니다.',
        shareBtn: '이 화면 링크 복사',
        copied: '링크를 복사했습니다',
        copyFail: '복사하지 못했습니다. 주소창의 링크를 복사해 주세요.'
      }
    : isJapanese
    ? {
        lang: 'ja',
        frameTitle: '釜山のスポットを示すインタラクティブマップ',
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
          frameTitle: '標示釜山地點的互動地圖',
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
          frameTitle: 'Interactive map of Busan places',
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

  var places = Array.prototype.slice.call(document.querySelectorAll('.g2b-place'));
  var layout = document.querySelector('.g2b-map-layout');
  var placeholder = root.querySelector('[data-map-placeholder]');
  var status = root.querySelector('[data-map-status]');
  var note = root.querySelector('[data-map-note]');
  var current = root.querySelector('[data-map-current]');
  var mobile = window.matchMedia ? window.matchMedia('(max-width: 899px)') : { matches: false };
  var map = null;
  var markers = {};
  var selected = '';
  var BUSAN = [35.1379, 129.0756];

  function track(name, params) {
    try {
      if (typeof window.gtag === 'function') {
        window.gtag('event', name, Object.assign({ page_location: window.location.href }, params || {}));
      }
    } catch (e) { /* analytics is optional */ }
  }
  function placeName(p) {
    var heading = p.querySelector('h3');
    return heading ? ((heading.firstChild && heading.firstChild.textContent) || heading.textContent || '').trim() : '';
  }
  function coords(p) {
    var lat = parseFloat(p.getAttribute('data-lat'));
    var lng = parseFloat(p.getAttribute('data-lng'));
    return (isFinite(lat) && isFinite(lng)) ? [lat, lng] : null;
  }
  function text(el) { return el ? (el.textContent || '').trim() : ''; }
  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; });
  }

  /* Short card shown when a pin is tapped: name, type/area, signature dish,
     one-line description, guide link and directions, all copied from the list card. */
  function popupHtml(p) {
    var h = p.querySelector('h3');
    var ko = h ? text(h.querySelector('span')) : '';
    var cat = text(p.querySelector('.g2b-place-cat'));
    var area = text(p.querySelector('.g2b-place-area'));
    var menu = text(p.querySelector('.g2b-place-menu'));
    var why = text(p.querySelector('.g2b-place-why'));
    var links = ['[data-map-guide]', '[data-map-directions]', '[data-map-open]'].map(function (sel) {
      var a = p.querySelector(sel);
      if (!a) return '';
      var ext = a.getAttribute('target') === '_blank' ? ' target="_blank" rel="noopener noreferrer"' : '';
      var hl = a.getAttribute('hreflang') ? ' hreflang="' + esc(a.getAttribute('hreflang')) + '"' : '';
      return '<a href="' + esc(a.getAttribute('href')) + '"' + ext + hl + ' data-popup-link="' + sel.replace(/[\[\]]/g, '') + '">' + esc(text(a)) + '</a>';
    }).join('');
    return '<div class="g2b-pop"><p class="g2b-pop-meta">' + esc([cat, area].filter(Boolean).join(' · ')) + '</p>' +
      '<p class="g2b-pop-name">' + esc(placeName(p)) + (ko && ko !== placeName(p) ? ' <span lang="ko">' + esc(ko) + '</span>' : '') + '</p>' +
      (menu ? '<p class="g2b-pop-menu">' + esc(menu) + '</p>' : '') +
      (why ? '<p class="g2b-pop-why">' + esc(why) + '</p>' : '') +
      '<p class="g2b-pop-links">' + links + '</p></div>';
  }

  function pinIcon(p) {
    return window.L.divIcon({
      className: 'g2b-pin g2b-pin-' + (p.getAttribute('data-cat') || 'food'),
      html: '<span aria-hidden="true"></span>',
      iconSize: [36, 36],
      iconAnchor: [18, 18],
      popupAnchor: [0, -14]
    });
  }

  function initMap() {
    if (!window.L || !placeholder) return false;
    var el = document.createElement('div');
    el.className = 'g2b-map-frame g2b-map-leaflet';
    el.setAttribute('role', 'region');
    el.setAttribute('aria-label', T.frameTitle);
    placeholder.replaceWith(el);
    map = window.L.map(el, { scrollWheelZoom: false, tap: true }).setView(BUSAN, 11);
    window.L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
      maxZoom: 19,
      attribution: '&copy; <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener noreferrer">OpenStreetMap</a>'
    }).addTo(map);
    map.attributionControl.setPrefix('<a href="https://leafletjs.com" target="_blank" rel="noopener noreferrer">Leaflet</a>');
    places.forEach(function (p) {
      var c = coords(p);
      if (!c) return;
      var m = window.L.marker(c, { icon: pinIcon(p), title: placeName(p), alt: placeName(p), keyboard: true, riseOnHover: true });
      m.bindPopup(function () { return popupHtml(p); }, { maxWidth: 280, minWidth: 220, autoPanPaddingTopLeft: [12, 96], autoPanPaddingBottomRight: [12, 90] });
      m.on('click', function () { select(p, false); });
      markers[p.id] = m;
      var show = p.querySelector('[data-map-show]');
      if (show) show.hidden = false;
    });
    map.on('popupopen', function (ev) {
      var node = ev.popup.getElement();
      if (!node) return;
      Array.prototype.forEach.call(node.querySelectorAll('[data-popup-link]'), function (a) {
        a.addEventListener('click', function () {
          var kind = a.getAttribute('data-popup-link');
          track(kind === 'data-map-directions' ? 'map_directions_click' : (kind === 'data-map-guide' ? 'related_guide_click' : 'map_click'), { place_name: selected, link_source: 'map_popup' });
        });
      });
    });
    if (note) note.hidden = false;
    return true;
  }

  function select(p, fromList) {
    selected = p.id;
    places.forEach(function (o) { o.classList.toggle('is-selected', o === p); });
    if (current) current.textContent = placeName(p);
    track('map_place_select', { place_name: placeName(p), place_area: p.getAttribute('data-area'), select_source: fromList ? 'list' : 'pin' });
    updateHash();
  }

  function showOnMap(p) {
    var m = markers[p.id];
    if (!m || !map) return;
    if (mobile.matches) setView('map');
    map.setView(m.getLatLng(), Math.max(map.getZoom(), 15));
    m.openPopup();
    select(p, true);
    if (mobile.matches) root.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }

  function fitVisible() {
    if (!map) return;
    var pts = places.filter(function (p) { return !p.hidden && markers[p.id]; }).map(function (p) { return markers[p.id].getLatLng(); });
    if (pts.length === 1) map.setView(pts[0], 15);
    else if (pts.length > 1) map.fitBounds(window.L.latLngBounds(pts), { padding: [28, 28], maxZoom: 15 });
  }

  function syncMarkers() {
    if (!map) return;
    places.forEach(function (p) {
      var m = markers[p.id];
      if (!m) return;
      if (p.hidden) { if (map.hasLayer(m)) map.removeLayer(m); }
      else if (!map.hasLayer(m)) m.addTo(map);
    });
  }

  /* Map / list toggle (phones). Desktop always shows both side by side. */
  var viewBtns = Array.prototype.slice.call(document.querySelectorAll('[data-view-btn]'));
  function setView(v) {
    if (!layout) return;
    layout.setAttribute('data-view', v);
    viewBtns.forEach(function (b) {
      var on = b.getAttribute('data-view-btn') === v;
      b.classList.toggle('is-active', on);
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
    if (map) setTimeout(function () { map.invalidateSize(); }, 60);
  }
  viewBtns.forEach(function (b) {
    b.addEventListener('click', function () {
      setView(b.getAttribute('data-view-btn'));
      track('map_view_toggle', { view: b.getAttribute('data-view-btn') });
    });
  });

  if (!initMap() && status) status.textContent = T.unavailable;

  places.forEach(function (p) {
    var show = p.querySelector('[data-map-show]');
    if (show) show.addEventListener('click', function () { showOnMap(p); });
    var dir = p.querySelector('[data-map-directions]');
    if (dir) dir.addEventListener('click', function () {
      track('map_directions_click', { place_name: placeName(p), place_area: p.getAttribute('data-area'), link_source: 'list' });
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
      if (selected) parts.push('p=' + selected);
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
    syncMarkers();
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
      track('map_filter_share', { area: area, cat: cat, place_selected: selected ? 'yes' : 'no', copied: ok });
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
        fitVisible();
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
  setView(mobile.matches ? 'map' : 'both');
  var linked = '';
  try { linked = new URLSearchParams(window.location.hash.replace(/^#/, '')).get('p') || ''; } catch (e) { linked = ''; }
  var linkedPlace = /^place-\d+$/.test(linked) ? document.getElementById(linked) : null;
  if (linkedPlace && markers[linked]) {
    map.setView(markers[linked].getLatLng(), 15);
    markers[linked].openPopup();
    select(linkedPlace, false);
  } else {
    fitVisible();
  }

  /* Links inside the page (for example the Korean "한눈에 보기" list: #area=nampo or
     #area=nampo&p=place-9) only change the hash, so apply the filter and the place again. */
  window.addEventListener('hashchange', function () {
    try {
      var params = new URLSearchParams(window.location.hash.replace(/^#/, ''));
      pickFilter(params);
      var p = params.get('p') || '';
      var node = /^place-\d+$/.test(p) ? document.getElementById(p) : null;
      if (node && markers[node.id] && map) {
        if (mobile.matches) setView('map');
        map.setView(markers[node.id].getLatLng(), Math.max(map.getZoom(), 15));
        markers[node.id].openPopup();
        select(node, true);
      }
    } catch (e) { /* keep the current view */ }
  });
})();
