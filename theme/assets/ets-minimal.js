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

/* "Add to cart" slides the cart panel open, so the tap visibly does something (same as the theme setting
   "Add to cart auto-opens drawer", kept on here so a settings reset cannot turn it off). */
(function () {
  function on() { var c = document.querySelector('cart-drawer-component'); if (c) c.setAttribute('auto-open', ''); }
  on(); document.addEventListener('DOMContentLoaded', on); document.addEventListener('cart:update', on, true);
})();

/* After "Add to cart" opens the cart panel, it closes by itself 4 seconds later unless the customer touches it.
   A panel the customer opened themselves is never auto-closed. */
(function () {
  var armed = false, timer;
  function dlg() { return document.querySelector('#cart-drawer dialog'); }
  function stop() { clearTimeout(timer); }
  document.addEventListener('click', function (e) {
    if (e.target.closest && e.target.closest('.add-to-cart-button, form[action*="/cart/add"] [type="submit"]')) { var d = dlg(); armed = !!d && !d.open; }
  }, true);
  document.addEventListener('cart:update', function () {
    if (!armed) return; armed = false; stop();
    timer = setTimeout(function () { var w = document.getElementById('cart-drawer'), d = dlg(); if (d && d.open && w && w.close) w.close(); }, 4000);
  });
  ['pointerdown', 'pointermove', 'keydown', 'focusin', 'wheel', 'touchstart'].forEach(function (t) {
    document.addEventListener(t, function (e) { var d = dlg(); if (d && d.open && d.contains(e.target)) stop(); }, { capture: true, passive: true });
  });
})();
