// Mobile nav
const toggle = document.querySelector('.nav-toggle');
const nav = document.getElementById('nav');
if (toggle && nav) {
  toggle.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    toggle.setAttribute('aria-expanded', String(open));
    toggle.textContent = open ? 'Close' : 'Menu';
  });
}

// Reveal once on entry (no-op if reduced motion; CSS handles it)
const els = document.querySelectorAll('.reveal');
if ('IntersectionObserver' in window) {
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -60px 0px' });
  els.forEach((el) => io.observe(el));
} else {
  els.forEach((el) => el.classList.add('in'));
}

// Prefill concern from ?route=
const route = new URLSearchParams(location.search).get('route');
const stage = document.getElementById('stage');
if (route && stage) {
  if ([...stage.options].some((o) => o.value === route)) stage.value = route;
}

// Enquiry form: client-side checks + immediate feedback.
// DESIGN PREVIEW: no endpoint connected until client approval (see CLAUDE.md).
const form = document.getElementById('enquiry');
if (form) {
  const status = document.getElementById('form-status');
  const method = form.querySelectorAll('input[name="method"]');
  const contactInput = document.getElementById('contact');
  const contactLabel = document.getElementById('contact-label');
  const syncMethod = () => {
    const m = form.querySelector('input[name="method"]:checked')?.value || 'phone';
    const email = m === 'email';
    contactLabel.textContent = email ? 'Email address' : (m === 'whatsapp' ? 'WhatsApp number' : 'Phone number');
    contactInput.type = email ? 'email' : 'tel';
    contactInput.autocomplete = email ? 'email' : 'tel';
  };
  method.forEach((r) => r.addEventListener('change', syncMethod));
  syncMethod();

  const setErr = (el, msg) => {
    const err = document.getElementById(el.id + '-error');
    el.setAttribute('aria-invalid', msg ? 'true' : 'false');
    if (err) err.textContent = msg || '';
  };
  form.addEventListener('submit', (ev) => {
    ev.preventDefault();
    let first = null;
    form.querySelectorAll('[required]').forEach((el) => {
      let msg = '';
      if (!el.value.trim()) msg = 'Please fill this in.';
      else if (el.type === 'email' && !/^\S+@\S+\.\S+$/.test(el.value)) msg = 'Please check the email address.';
      else if (el.type === 'tel' && el.value.replace(/\D/g, '').length < 7) msg = 'Please check the number.';
      setErr(el, msg);
      if (msg && !first) first = el;
    });
    if (first) {
      status.hidden = false; status.className = 'form-status err';
      status.textContent = 'A few details need attention before we can send this.';
      first.focus();
      return;
    }
    const btn = form.querySelector('button[type="submit"]');
    btn.setAttribute('aria-busy', 'true'); btn.textContent = 'Sending…';
    setTimeout(() => {
      btn.removeAttribute('aria-busy'); btn.textContent = 'Send enquiry';
      status.hidden = false; status.className = 'form-status ok';
      status.innerHTML = '<strong>Thank you. Your enquiry has been received.</strong><br>XLA will contact you directly to arrange your free consultation. (Design preview: nothing was sent.)';
      status.focus();
      form.reset(); syncMethod();
    }, 700);
  });
}
