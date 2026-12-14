(() => {
  const cfg = JSON.parse(document.getElementById('site-config').textContent);
  const en = cfg.language === 'en';
  const syncLanguageLink = () => document.querySelectorAll('.language-switch a').forEach(link => {
    const target = new URL(link.href);
    target.hash = window.location.hash;
    link.href = target.href;
  });
  window.addEventListener('hashchange', syncLanguageLink);
  syncLanguageLink();
  const toggle = document.querySelector('.menu-toggle');
  const nav = document.getElementById('navigation');
  const closeMenu = () => { toggle.setAttribute('aria-expanded', 'false'); nav.classList.remove('is-open'); };
  toggle.addEventListener('click', () => {
    const open = toggle.getAttribute('aria-expanded') !== 'true';
    toggle.setAttribute('aria-expanded', String(open)); nav.classList.toggle('is-open', open);
  });
  nav.querySelectorAll('a').forEach(a => a.addEventListener('click', closeMenu));
  document.addEventListener('keydown', e => { if(e.key === 'Escape' && nav.classList.contains('is-open')) {closeMenu();toggle.focus();} });
  document.querySelectorAll('[data-unavailable]').forEach(a => a.addEventListener('click', e => e.preventDefault()));
  const form = document.getElementById('message-form');
  const submit = document.getElementById('send-message');
  const focus = document.getElementById('focus');
  const preview = document.getElementById('message-preview');
  const status = document.getElementById('copy-status');
  const makeMessage = () => {
    const fields = new FormData(form);
    const racket = String(fields.get('racket') || '').trim();
    const note = String(fields.get('note') || '').trim();
    const lines = [en ? 'Hi Mike, I would like to book an appointment to have my tennis racket strung.' : 'Hoi Mike, ik wil graag een afspraak maken voor het bespannen van mijn tennisracket.', `${en ? 'My preference' : 'Mijn voorkeur'}: ${fields.get('focus')}.`];
    if (racket) lines.push(`${en ? 'My racket' : 'Mijn racket'}: ${racket}.`);
    if (note) lines.push(`${en ? 'My question' : 'Mijn vraag'}: ${note}`);
    if (fields.get('urgent')) lines.push(en ? 'I would like same-day service (+ €5), subject to availability.' : 'Ik vraag service op dezelfde dag aan (+ €5), als dit mogelijk is.');
    lines.push(en ? 'When can I drop off and collect my racket?' : 'Wanneer kan ik mijn racket brengen en ophalen?');
    return lines.join('\n');
  };
  const updatePreview = () => {preview.value = makeMessage(); status.textContent = '';};
  form.addEventListener('input', updatePreview);
  form.addEventListener('change', updatePreview);
  document.querySelectorAll('.focus-link').forEach(link => link.addEventListener('click', () => {
    focus.value = link.dataset.focus;
    updatePreview();
  }));
  if (cfg.whatsappNumber) submit.disabled = false;
  form.addEventListener('submit', e => {
    e.preventDefault();
    if (!cfg.whatsappNumber) return;
    window.location.assign(`https://wa.me/${cfg.whatsappNumber}?text=${encodeURIComponent(makeMessage())}`);
  });
  document.getElementById('copy-message').addEventListener('click', async () => {
    updatePreview();
    try {
      await navigator.clipboard.writeText(preview.value);
      status.textContent = en ? 'Message copied. You can paste it into WhatsApp.' : 'Bericht gekopieerd. Je kunt het in WhatsApp plakken.';
    } catch {
      document.querySelector('.message-details').open = true;
      preview.focus(); preview.select();
      status.textContent = en ? 'Select and copy the message above.' : 'Selecteer en kopieer het bericht hierboven.';
    }
  });
  updatePreview();
})();
