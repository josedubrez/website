/* Case-study pages: diagram tabs and horizontal screenshot accordion */
(function () {
  const tabs = [...document.querySelectorAll('.dtab')];
  const frame = document.getElementById('dframe');
  const full = document.getElementById('dfull');
  tabs.forEach(tab => tab.addEventListener('click', () => {
    tabs.forEach(t => t.setAttribute('aria-selected', String(t === tab)));
    frame.src = tab.dataset.src;
    full.href = tab.dataset.src;
  }));

  const box = document.getElementById('lightbox');
  const big = box.querySelector('img');
  const closeBtn = document.getElementById('lb-close');
  let lastFocus = null;
  const open = img => {
    lastFocus = document.activeElement;
    big.src = img.src; big.alt = img.alt;
    document.getElementById('lb-title').textContent = img.alt;
    box.hidden = false;
    document.body.style.overflow = 'hidden';
    closeBtn.focus();
  };
  const close = () => {
    if (box.hidden) return;
    box.hidden = true;
    document.body.style.overflow = '';
    if (lastFocus) lastFocus.focus();
  };
  closeBtn.addEventListener('click', close);
  box.addEventListener('click', e => { if (e.target === box || e.target.classList.contains('lb-stage')) close(); });

  const items = [...document.querySelectorAll('.shot-item')];
  const activate = item => items.forEach(it => {
    const on = it === item;
    it.dataset.active = String(on);
    it.querySelector('.shot-btn').setAttribute('aria-expanded', String(on));
  });
  let timer;
  items.forEach((item, i) => {
    const btn = item.querySelector('.shot-btn');
    const img = item.querySelector('img');
    btn.addEventListener('click', () => {
      if (item.dataset.active === 'true') open(img); else activate(item);
    });
    item.querySelector('.shot-zoom').addEventListener('click', () => open(img));
    item.addEventListener('mouseenter', () => {
      if (!matchMedia('(hover: hover)').matches) return;
      clearTimeout(timer); timer = setTimeout(() => activate(item), 140);
    });
    item.addEventListener('mouseleave', () => clearTimeout(timer));
    btn.addEventListener('keydown', e => {
      const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
      if (!d) return;
      e.preventDefault();
      const next = items[(i + d + items.length) % items.length];
      activate(next); next.querySelector('.shot-btn').focus();
    });
  });
  addEventListener('keydown', e => {
    if (box.hidden) return;
    if (e.key === 'Escape') close();
    if (e.key === 'Tab') { e.preventDefault(); closeBtn.focus(); }
  });
})();
