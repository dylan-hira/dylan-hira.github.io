/* Progressive enhancement: navigation and full images work without this file. */
document.documentElement.classList.add('js');
const menu = document.querySelector('.menu-toggle');
const nav = document.querySelector('#site-nav');
if (menu && nav) {
  menu.hidden = false;
  const closeMenu = () => {
    menu.setAttribute('aria-expanded', 'false');
    nav.classList.remove('is-open');
  };
  menu.addEventListener('click', () => {
    const open = menu.getAttribute('aria-expanded') !== 'true';
    menu.setAttribute('aria-expanded', String(open));
    nav.classList.toggle('is-open', open);
  });
  nav.addEventListener('click', event => {
    if (event.target.closest('a')) closeMenu();
  });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') {
      closeMenu();
      menu.focus();
    }
  });
  matchMedia('(max-width: 650px)').addEventListener('change', closeMenu);
}

const viewer = document.querySelector('.image-dialog');
if (viewer && typeof viewer.showModal === 'function') {
  let trigger;
  const image = viewer.querySelector('img');
  const caption = viewer.querySelector('.dialog-caption');
  const original = viewer.querySelector('.original-link');
  document.querySelectorAll('[data-enlarge]').forEach(link => {
    link.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      const thumbnail = link.querySelector('img');
      if (!thumbnail) return;
      event.preventDefault();
      trigger = link;
      image.src = link.href;
      image.alt = thumbnail.alt;
      image.width = thumbnail.naturalWidth || thumbnail.width;
      image.height = thumbnail.naturalHeight || thumbnail.height;
      const captionText = (link.dataset.caption
        ?? link.closest('figure')?.querySelector('figcaption')?.textContent
        ?? '').trim();
      caption.textContent = captionText;
      caption.hidden = !captionText;
      image.alt = thumbnail.alt || 'Full-size project screenshot';
      original.href = link.href;
      viewer.showModal();
      viewer.querySelector('.dialog-scroll').scrollTo(0, 0);
    });
  });
  viewer.querySelector('.dialog-close').addEventListener('click', () => viewer.close());
  viewer.addEventListener('keydown', event => {
    if (event.key !== 'Tab') return;
    const controls = [...viewer.querySelectorAll('button, a[href], [tabindex="0"]')]
      .filter(control => control.checkVisibility());
    const first = controls[0];
    const last = controls[controls.length - 1];
    if (event.shiftKey && document.activeElement === first) {
      event.preventDefault();
      last.focus();
    } else if (!event.shiftKey && document.activeElement === last) {
      event.preventDefault();
      first.focus();
    }
  });
  viewer.addEventListener('click', event => {
    if (event.target === viewer) {
      const bounds = viewer.getBoundingClientRect();
      if (event.clientX < bounds.left || event.clientX > bounds.right || event.clientY < bounds.top || event.clientY > bounds.bottom) viewer.close();
    }
  });
  viewer.addEventListener('close', () => trigger?.focus());
}
