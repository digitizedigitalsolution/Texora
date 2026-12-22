(() => {
  const toggle = document.querySelector('.menu-toggle');
  const nav = document.querySelector('.main-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', () => {
      const open = toggle.getAttribute('aria-expanded') !== 'true';
      toggle.setAttribute('aria-expanded', String(open));
      nav.classList.toggle('open', open);
    });
    nav.addEventListener('click', event => {
      if (event.target.closest('a')) {
        toggle.setAttribute('aria-expanded', 'false');
        nav.classList.remove('open');
      }
    });
  }
  const dialog = document.querySelector('.preview-dialog');
  if (dialog) {
    document.querySelectorAll('[data-preview]').forEach(button => {
      button.addEventListener('click', () => {
        const image = dialog.querySelector('img');
        image.src = button.dataset.preview;
        image.alt = button.dataset.caption;
        dialog.querySelector('p').textContent = button.dataset.caption;
        dialog.showModal();
      });
    });
    dialog.querySelector('.preview-close').addEventListener('click', () => dialog.close());
    dialog.addEventListener('click', event => {
      if (event.target === dialog) dialog.close();
    });
  }
})();
