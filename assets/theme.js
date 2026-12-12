(function () {
  // Mobile menu
  var toggle = document.querySelector('[data-menu-toggle]');
  var nav = document.querySelector('[data-mobile-nav]');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.hasAttribute('data-open');
      if (open) nav.removeAttribute('data-open'); else nav.setAttribute('data-open', '');
      toggle.setAttribute('aria-expanded', String(!open));
    });
  }

  // Reveal on scroll
  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -10% 0px' });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('is-in'); });
  }

  // Product form: size picker, custom measurements, variant id
  document.querySelectorAll('[data-product-form]').forEach(function (form) {
    var variants = [];
    var json = form.querySelector('[data-variants]');
    if (json) { try { variants = JSON.parse(json.textContent); } catch (e) {} }
    var idInput = form.querySelector('[name="id"]');
    var sizeLine = form.querySelector('[data-size-line]');
    var note = form.querySelector('[data-custom-note]');
    var prop = form.querySelector('[data-custom-prop]');
    var submit = form.querySelector('[type="submit"]');

    function update() {
      var picked = form.querySelector('input[name="size-choice"]:checked');
      if (!picked) return;
      var custom = picked.value === '__custom__';
      if (sizeLine) sizeLine.textContent = custom ? 'Custom measurements' : picked.value;
      if (note) note.hidden = !custom;
      if (prop) prop.disabled = !custom;
      if (!variants.length || !idInput) return;
      // Custom measurements use the first variant (or one titled "Custom").
      var match = custom
        ? (variants.find(function (v) { return /custom/i.test(v.title); }) || variants[0])
        : variants.find(function (v) { return v.options.indexOf(picked.value) !== -1; });
      if (match) {
        idInput.value = match.id;
        if (submit) {
          submit.disabled = !match.available;
          submit.textContent = match.available ? submit.dataset.label : 'Sold out';
        }
      }
    }
    form.addEventListener('change', update);
    update();
  });
})();
