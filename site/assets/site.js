{
  const btn = document.querySelector('.menu-btn'), nav = document.getElementById('nav');
  if (btn && nav) btn.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
  });

  const form = document.getElementById('qform');
  if (form) {
    const out = document.getElementById('qout'), msgEl = document.getElementById('qmsg');
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const v = (id) => (document.getElementById(id).value || '').trim();
      const name = v('q-name');
      if (!name) { document.getElementById('q-name').focus(); return; }
      const lines = [
        'Hi Adolfo, quote request from the Dr. Scratch website.',
        'Name: ' + name,
        v('q-city') && 'City: ' + v('q-city'),
        v('q-car') && 'Car: ' + v('q-car'),
        'Repair: ' + v('q-type'),
        v('q-notes') && 'Notes: ' + v('q-notes'),
        'Photos attached.'
      ].filter(Boolean);
      const text = lines.join('\n');
      msgEl.textContent = text;
      out.classList.add('on');
      window.location.href = 'sms:+19519336030?&body=' + encodeURIComponent(text);
    });
    const copy = document.getElementById('qcopy');
    if (copy) copy.addEventListener('click', async () => {
      try { await navigator.clipboard.writeText(msgEl.textContent); copy.textContent = 'Copied'; }
      catch (err) { copy.textContent = 'Select the text above to copy'; }
    });
  }
}
