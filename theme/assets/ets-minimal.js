/* ETS minimal look: adds a search button to the slim header. The theme's own search form is hidden until it is pressed. */
(function () {
  var tools = document.querySelector('#header-group .ets-tools'), form = document.querySelector('#header-group .ets-search');
  if (!tools || !form) return;
  var root = document.documentElement, btn = document.createElement('button');
  btn.type = 'button'; btn.className = 'ets-tool ets-search-toggle';
  btn.setAttribute('aria-label', 'Search'); btn.setAttribute('aria-expanded', 'false');
  btn.innerHTML = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/></svg>';
  tools.insertBefore(btn, tools.firstChild);
  function set(open) {
    root.classList.toggle('ets-search-open', open); btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    if (open) { var input = form.querySelector('input'); if (input) input.focus(); }
  }
  btn.addEventListener('click', function () { set(!root.classList.contains('ets-search-open')); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && root.classList.contains('ets-search-open')) { set(false); btn.focus(); } });
  document.addEventListener('click', function (e) { if (!form.contains(e.target) && !btn.contains(e.target)) set(false); });
})();

/* Cart panel behaviour. The theme announces cart changes as "shopify:cart:lines-update" (it used to be "cart:update").
   1. "Add to cart" slides the panel open, so the tap visibly does something.
   2. A panel opened by an add closes by itself 4 seconds later unless the customer touches or points at it.
      A panel the customer opened from the bag icon is never auto-closed.
   3. The old "cart:update" signal is re-sent so the number on the bag icon (ets-2026.js) keeps up. */
(function () {
  var timer;
  function dlg() { return document.querySelector('#cart-drawer dialog'); }
  function mark() { var c = document.querySelector('cart-drawer-component'); if (c) c.setAttribute('auto-open', ''); }
  mark(); document.addEventListener('DOMContentLoaded', mark);
  document.addEventListener('shopify:cart:lines-update', function (e) {
    mark();
    var d = dlg(), auto = e.action === 'add' && d && !d.open;
    Promise.resolve(e.promise).catch(function () {}).then(function () {
      document.dispatchEvent(new Event('cart:update'));
      if (!auto) return;
      clearTimeout(timer);
      timer = setTimeout(function () { var w = document.getElementById('cart-drawer'), d = dlg(); if (d && d.open && w && w.close) w.close(); }, 4000);
    });
  }, true);
  ['pointerdown', 'pointermove', 'keydown', 'wheel', 'touchstart'].forEach(function (t) {
    document.addEventListener(t, function (e) { var d = dlg(); if (d && d.open && d.contains(e.target)) clearTimeout(timer); }, { capture: true, passive: true });
  });
})();
