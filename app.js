const toggle = document.querySelector('.menu-toggle');
const nav = document.querySelector('#navigation');
function closeMenu() {
  toggle.setAttribute('aria-expanded','false');
  nav.classList.remove('open');
}
toggle.addEventListener('click', () => {
  const open = toggle.getAttribute('aria-expanded') !== 'true';
  toggle.setAttribute('aria-expanded', String(open));
  nav.classList.toggle('open', open);
});
nav.addEventListener('click', e => { if (e.target.closest('a')) closeMenu(); });
document.addEventListener('keydown', e => { if(e.key === 'Escape') closeMenu(); });
document.querySelector('#year').textContent = new Date().getFullYear();
const form = document.querySelector('#contact-form');
if (form) {
  const params = new URLSearchParams(location.search);
  form.elements.service.value = params.get('service') || '';
  form.addEventListener('submit', e => {
    e.preventDefault();
    if (!form.reportValidity()) return;
    const data = new FormData(form);
    const body = ['Name: '+data.get('name'),'Email: '+data.get('email'),'Service: '+data.get('service'),'','Project details:',data.get('message')].join('\n');
    const link = 'mailto:digitizedigitalsolution@gmail.com?subject='+encodeURIComponent('Project enquiry — Digitize Digital Solutions')+'&body='+encodeURIComponent(body);
    document.querySelector('#form-status').textContent = 'Email draft prepared for Digitize Digital Solutions.';
    location.href = link;
  });
}
