// Live Labels customer account.
//
// Sign-in goes through the account Worker (config.js → api), which proves who
// the customer is and returns a Polar customer session token. Everything else
// (plan, license keys, computers, invoices) is read and changed straight from
// Polar's customer portal API with that token. Nothing is stored here except
// the session, in this browser's localStorage.
(() => {
  'use strict';
  // Never run inside another site's frame (clickjacking): GitHub Pages can't
  // send frame-ancestors, and nothing on this page works without this script.
  if (window.top !== window.self) {
    document.body.textContent = 'Open your Live Labels account at https://livelabels.app/account/';
    return;
  }
  const C = window.LL_ACCOUNT || {};
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
  const icon = (id) => `<svg aria-hidden="true"><use href="#i-${id}"/></svg>`;
  const SKEY = 'll_account_session';

  // ================================================================ session
  const Session = {
    get() {
      try { return JSON.parse(localStorage.getItem(SKEY)) || null; } catch { return null; }
    },
    set(s) { localStorage.setItem(SKEY, JSON.stringify(s)); },
    clear() { localStorage.removeItem(SKEY); },
  };

  async function api(path, body) {
    let res;
    try {
      res = await fetch(C.api.replace(/\/+$/, '') + path, {
        method: body === undefined ? 'GET' : 'POST',
        headers: body === undefined ? {} : { 'Content-Type': 'application/json' },
        body: body === undefined ? undefined : JSON.stringify(body),
      });
    } catch {
      throw Object.assign(new Error("Can't reach Live Labels right now. Check your internet connection and try again."), { status: 0 });
    }
    const data = await res.json().catch(() => ({}));
    if (!res.ok) throw Object.assign(new Error(data.error || 'Something went wrong. Please try again.'), { status: res.status });
    return data;
  }

  let refreshing = null;
  async function token({ force = false } = {}) {
    const s = Session.get();
    if (!s) throw Object.assign(new Error('Signed out'), { status: 401 });
    const left = Date.parse(s.expires_at) - Date.now();
    if (!force && left > 60_000) return s.token;
    refreshing ||= api('/session/refresh', { refresh: s.refresh })
      .then((n) => { Session.set({ ...s, ...n }); return n.token; })
      .finally(() => { refreshing = null; });
    return refreshing;
  }

  // The Polar API version for today (config.js → polarVersions). Without the
  // header Polar answers with its Current version, which changes every quarter.
  const polarVersion = () => (C.polarVersions || []).filter((v) => Date.now() >= v.from).at(-1)?.version || '';

  async function polar(method, path, body, { auth = true, retry = true } = {}) {
    const headers = { Accept: 'application/json' };
    if (body) headers['Content-Type'] = 'application/json';
    if (auth) headers.Authorization = `Bearer ${await token()}`;
    const version = polarVersion();
    const send = (h) => fetch(C.polarApi + path, { method, headers: h, body: body ? JSON.stringify(body) : undefined });
    let res;
    try {
      res = await send(version ? { ...headers, 'Polar-Version': version } : headers);
    } catch {
      // If the browser refused the version header (CORS), the account still has
      // to open: ask once more without it.
      try {
        if (!version) throw new Error();
        res = await send(headers);
      } catch {
        throw new Error("Can't reach the billing server right now. Check your internet connection.");
      }
    }
    if (res.status === 401 && auth && retry) {
      await token({ force: true });
      return polar(method, path, body, { auth, retry: false });
    }
    if (res.status === 204 || res.status === 202) return {};
    const data = await res.json().catch(() => ({}));
    if (!res.ok) {
      const d = data.detail;
      const msg = typeof d === 'string' ? d : Array.isArray(d) ? d.map((x) => x.msg).join(' ') : '';
      throw Object.assign(new Error(msg || `Something went wrong (${res.status}). Please try again.`), { status: res.status });
    }
    return data;
  }

  // ================================================================ formatting
  const fmtDate = (iso) => (iso ? new Date(iso).toLocaleDateString(undefined, { year: 'numeric', month: 'short', day: 'numeric' }) : '–');
  const money = (cents, cur = 'usd') => new Intl.NumberFormat(undefined, { style: 'currency', currency: String(cur).toUpperCase(), minimumFractionDigits: cents % 100 ? 2 : 0 }).format((cents || 0) / 100);
  const daysUntil = (iso) => Math.max(0, Math.ceil((Date.parse(iso) - Date.now()) / 86_400_000));
  const planKeyOf = (sub) => (sub?.product_id === C.plans.yearly.productId || sub?.recurring_interval === 'year' ? 'yearly' : 'monthly');
  const checkoutUrl = (plan) => {
    const u = new URL(C.plans[plan].checkout);
    if (state.me?.email) u.searchParams.set('customer_email', state.me.email);
    return u.toString();
  };
  // What a year of monthly costs minus the yearly price, in cents.
  const centsOf = (price) => Math.round(parseFloat(String(price).replace(/[^\d.]/g, '')) * 100);
  const yearlySaving = () => 12 * centsOf(C.plans.monthly.price) - centsOf(C.plans.yearly.price);
  const portalUrl = () => Session.get()?.portal_url || C.portalUrl;

  // ================================================================ UI helpers
  function toast(msg, kind = 'ok') {
    const el = document.createElement('div');
    el.className = `toast ${kind}`;
    el.innerHTML = `${icon(kind === 'bad' ? 'alert' : 'check')}<span>${esc(msg)}</span>`;
    const box = $('#toasts');
    while (box.children.length >= 2) box.firstElementChild.remove();
    box.append(el);
    setTimeout(() => el.remove(), 4200);
  }

  function busy(btn, on) {
    if (!btn) return;
    if (on) {
      btn.dataset.label = btn.innerHTML;
      btn.setAttribute('aria-busy', 'true');
      btn.disabled = true;
      btn.innerHTML = `<span class="spinner" aria-hidden="true"></span>${esc(btn.dataset.busy || 'Working…')}`;
    } else {
      btn.removeAttribute('aria-busy');
      btn.disabled = false;
      if (btn.dataset.label) btn.innerHTML = btn.dataset.label;
    }
  }

  // Opens a dialog; resolves with its form data on confirm, null on cancel.
  function ask({ title, body, confirm = 'Confirm', cancel = 'Cancel', danger = false, onConfirm }) {
    const dlg = $('#dialog');
    const form = $('#dialog-body');
    form.innerHTML = `<h2 id="dialog-title">${esc(title)}</h2>${body}
      <p class="field-error" id="dialog-error" role="alert"></p>
      <div class="actions"><button class="btn btn-ghost" value="cancel" type="submit" formnovalidate>${esc(cancel)}</button>
      <button class="btn ${danger ? 'btn-danger' : 'btn-teal'}" value="ok" type="submit" id="dialog-ok">${esc(confirm)}</button></div>`;
    return new Promise((resolve) => {
      const done = (v) => { dlg.close(); resolve(v); };
      form.onsubmit = async (e) => {
        e.preventDefault();
        if (e.submitter?.value !== 'ok') return done(null);
        const fd = new FormData(form);
        if (!onConfirm) return done(fd);
        const btn = $('#dialog-ok');
        busy(btn, true);
        try {
          await onConfirm(fd);
          done(fd);
        } catch (err) {
          $('#dialog-error').textContent = err.message;
          busy(btn, false);
        }
      };
      dlg.oncancel = () => resolve(null);
      dlg.showModal();
      $('input, select, textarea', form)?.focus();
    });
  }

  // ================================================================ sign-in
  let emailOn = true;
  let resendTimer = 0;
  let pendingEmail = '';

  function showStep(name) {
    $$('#auth .step').forEach((el) => (el.hidden = el.id !== `f-${name}`));
    const first = $(`#f-${name} input`);
    if (first) setTimeout(() => first.focus(), 30);
  }

  function fieldError(id, msg) {
    const el = $(`#${id}-error`);
    el.textContent = msg || '';
    const input = { email: '#email', code: '#code', key: '#lkey' }[id];
    if (input) $(input).setAttribute('aria-invalid', msg ? 'true' : 'false');
  }

  function startResendCountdown() {
    const btn = $('#resend');
    let n = 30;
    clearInterval(resendTimer);
    btn.disabled = true;
    btn.textContent = `Resend code in ${n}s`;
    resendTimer = setInterval(() => {
      n -= 1;
      if (n <= 0) {
        clearInterval(resendTimer);
        btn.disabled = false;
        btn.textContent = 'Resend code';
      } else btn.textContent = `Resend code in ${n}s`;
    }, 1000);
  }

  async function signedIn(data, email = '') {
    Session.set({ token: data.token, expires_at: data.expires_at, refresh: data.refresh, portal_url: data.portal_url || '', email });
    await loadApp({ welcome: data.isNew });
  }

  async function showAuth(notice) {
    $('#app').hidden = true;
    $('#auth').hidden = false;
    $('#loading').hidden = true;
    document.title = 'Sign in | Live Labels';
    $$('#store-link, .store-link').forEach((a) => (a.href = C.storeUrl));
    const n = $('#auth-notice');
    n.hidden = !notice;
    if (notice) n.innerHTML = `${icon('alert')}<span>${esc(notice)}</span>`;
    if (!C.api) {
      $('#off-portal').href = C.portalUrl;
      return showStep('off');
    }
    try {
      emailOn = (await api('/config')).email;
    } catch {
      emailOn = true;
    }
    $('#key-back').hidden = !emailOn;
    showStep(emailOn ? 'email' : 'key');
  }

  function bindAuth() {
    $$('#auth [data-go]').forEach((b) => b.addEventListener('click', () => { fieldError('email'); fieldError('code'); fieldError('key'); showStep(b.dataset.go); }));

    $('#f-email').addEventListener('submit', async (e) => {
      e.preventDefault();
      const email = $('#email').value.trim();
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) return fieldError('email', 'Enter the email you use for Live Labels.');
      fieldError('email');
      const btn = e.submitter || $('#f-email .btn-primary');
      btn.dataset.busy = 'Sending code…';
      busy(btn, true);
      try {
        await api('/login/start', { email });
        pendingEmail = email.toLowerCase();
        $('#code-email').textContent = pendingEmail;
        $('#code').value = '';
        showStep('code');
        startResendCountdown();
      } catch (err) {
        fieldError('email', err.message);
      } finally {
        busy(btn, false);
      }
    });

    const code = $('#code');
    code.addEventListener('input', () => {
      const digits = code.value.replace(/\D/g, '').slice(0, 6);
      if (code.value !== digits) code.value = digits;
      fieldError('code');
      if (digits.length === 6) $('#f-code').requestSubmit();
    });

    $('#f-code').addEventListener('submit', async (e) => {
      e.preventDefault();
      const value = code.value.replace(/\D/g, '');
      if (value.length !== 6) return fieldError('code', 'Enter all 6 digits from the email.');
      const btn = $('#f-code .btn-primary');
      btn.dataset.busy = 'Signing in…';
      busy(btn, true);
      try {
        const data = await api('/login/verify', { email: pendingEmail, code: value });
        await signedIn(data, pendingEmail);
      } catch (err) {
        fieldError('code', err.message);
        code.select();
      } finally {
        busy(btn, false);
      }
    });

    $('#resend').addEventListener('click', async () => {
      try {
        await api('/login/start', { email: pendingEmail });
        toast('New code sent. Check your email.');
        startResendCountdown();
      } catch (err) {
        fieldError('code', err.message);
      }
    });

    $('#f-key').addEventListener('submit', async (e) => {
      e.preventDefault();
      const key = $('#lkey').value.trim();
      if (key.length < 8) return fieldError('key', 'Paste your whole license key.');
      const btn = $('#f-key .btn-primary');
      btn.dataset.busy = 'Checking key…';
      busy(btn, true);
      try {
        await signedIn(await api('/login/key', { key }));
      } catch (err) {
        fieldError('key', err.message);
      } finally {
        busy(btn, false);
      }
    });
  }

  // ================================================================ data
  const state = { me: null, subs: [], keys: [], orders: [], methods: [], trial: null, referral: null, errors: {} };

  async function loadData() {
    const [me, subs, keys, orders, methods, trial] = await Promise.allSettled([
      polar('GET', '/v1/customer-portal/customers/me'),
      polar('GET', '/v1/customer-portal/subscriptions/?limit=20'),
      polar('GET', '/v1/customer-portal/license-keys/?limit=20').then((r) =>
        Promise.all((r.items || []).map((k) => polar('GET', `/v1/customer-portal/license-keys/${k.id}`).catch(() => ({ ...k, activations: [] })))),
      ),
      polar('GET', '/v1/customer-portal/orders/?limit=50'),
      polar('GET', '/v1/customer-portal/customers/me/payment-methods'),
      api('/account/trial', { refresh: Session.get()?.refresh }),
    ]);
    if (me.status === 'rejected') throw me.reason;
    state.me = me.value;
    state.subs = subs.status === 'fulfilled' ? subs.value.items || [] : [];
    state.keys = keys.status === 'fulfilled' ? keys.value : [];
    state.orders = orders.status === 'fulfilled' ? (orders.value.items || []).sort((a, b) => b.created_at.localeCompare(a.created_at)) : [];
    state.methods = methods.status === 'fulfilled' ? methods.value.items || [] : [];
    state.trial = trial.status === 'fulfilled' ? trial.value : null;
    state.errors = { subs: subs.status === 'rejected', keys: keys.status === 'rejected', orders: orders.status === 'rejected' };
  }

  const LIVE = ['active', 'trialing', 'past_due', 'unpaid', 'incomplete'];
  function currentSub() {
    const sorted = [...state.subs].sort((a, b) => (b.started_at || b.created_at || '').localeCompare(a.started_at || a.created_at || ''));
    return sorted.find((s) => LIVE.includes(s.status)) || sorted[0] || null;
  }

  function subState(sub) {
    if (!sub) return { key: 'none', badge: '<span class="badge info">Free trial</span>' };
    if (sub.status === 'past_due' || sub.status === 'unpaid') return { key: 'past_due', badge: '<span class="badge bad">Payment failed</span>' };
    if (sub.status === 'incomplete') return { key: 'past_due', badge: '<span class="badge warn">Payment pending</span>' };
    if (['canceled', 'incomplete_expired'].includes(sub.status) || sub.ended_at) return { key: 'ended', badge: '<span class="badge">Ended</span>' };
    if (sub.cancel_at_period_end) return { key: 'ending', badge: '<span class="badge warn">Cancels soon</span>' };
    if (sub.status === 'trialing') return { key: 'trialing', badge: '<span class="badge info">Trial</span>' };
    return { key: 'active', badge: '<span class="badge ok">Active</span>' };
  }

  // ================================================================ views
  function planPicker(heading = 'Choose your plan') {
    const p = C.plans;
    const feat = ['Unlimited labels', 'Whatnot, TikTok Shop, eBay Live, Poshmark', 'Your logo and box numbers', 'Cancel any time'];
    const li = feat.map((f) => `<li>${icon('check')}${esc(f)}</li>`).join('');
    return `<h2>${esc(heading)}</h2>
      <div class="plans">
        <div class="plan-opt"><h3>Monthly</h3><div class="amt">${p.monthly.price}<small> / month</small></div><ul>${li}</ul>
          <a class="btn btn-ghost" href="${esc(checkoutUrl('monthly'))}">Choose monthly</a></div>
        <div class="plan-opt best"><span class="ribbon">${esc(p.yearly.note || 'Best value')}</span><h3>Yearly</h3><div class="amt">${p.yearly.price}<small> / year</small></div><ul>${li}</ul>
          <a class="btn btn-primary" href="${esc(checkoutUrl('yearly'))}">Choose yearly</a></div>
      </div>
      <p class="muted" style="font-size:14px;margin:14px 0 0">Founding member price: you keep it for as long as you stay subscribed. Payments are handled by Polar.</p>`;
  }

  function renderOverview() {
    const sub = currentSub();
    const st = subState(sub);
    const name = state.me?.name || state.me?.billing_name || '';
    const first = name.split(' ')[0];
    let banner = '';
    let plan = '';

    if (st.key === 'past_due') {
      banner = `<div class="notice bad">${icon('alert')}<div class="grow"><b>Your last payment didn't go through.</b> Update your card so your labels keep printing.</div><a class="btn btn-primary btn-sm" href="${esc(portalUrl())}" target="_blank" rel="noopener">Update card</a></div>`;
    }
    if (st.key === 'ending') {
      banner = `<div class="notice warn">${icon('alert')}<div class="grow">Your plan ends on <b>${fmtDate(sub.current_period_end)}</b>. Labels keep printing until then.</div><button class="btn btn-teal btn-sm" data-action="resume">Keep my plan</button></div>`;
    }

    if (st.key === 'none') {
      const t = state.trial?.trial;
      const r = state.trial?.rules || { days: 14, shows: 3, maxDays: 30 };
      const trialLine = !t
        ? `Start your free trial in the Chrome extension: ${r.days} days or your first ${r.shows} show days, whichever lasts longer (up to ${r.maxDays} days). Every feature, unlimited labels.`
        : t.ended
          ? `Your free trial ended on <b>${fmtDate(new Date(t.endsAt).toISOString())}</b>. Pick a plan below and labels print again straight away.`
          : `Started <b>${fmtDate(new Date(t.startedAt).toISOString())}</b>. ${t.showsLeft ? `<b>${t.showsLeft}</b> show day${t.showsLeft === 1 ? '' : 's'} left of ${r.shows}; ends by` : 'Ends'} <b>${fmtDate(new Date(t.endsAt).toISOString())}</b> (${t.daysLeft} day${t.daysLeft === 1 ? '' : 's'} left). Every feature, unlimited labels.`;
      if (t && !t.ended && t.daysLeft <= 3) {
        banner = `<div class="notice warn">${icon('alert')}<div class="grow">Your free trial ends in <b>${t.daysLeft} day${t.daysLeft === 1 ? '' : 's'}</b>. Pick a plan so labels keep printing in your next show.</div></div>`;
      }
      plan = `<div class="card plan">
          <div class="card-head"><h2>Your plan</h2>${t?.ended ? '<span class="badge">Trial ended</span>' : st.badge}</div>
          <div class="plan-name">Free trial</div>
          <p class="muted" style="margin:6px 0 0">${trialLine}</p>
          <div class="actions"><a class="btn btn-teal" href="${esc(C.storeUrl)}" target="_blank" rel="noopener">${icon('chrome')}Get the extension</a><a class="btn btn-ghost" href="/whatnot-auto-print-labels.html">Setup guide</a></div>
        </div>
        <div class="card">${planPicker('Ready to keep printing? Pick a plan')}</div>`;
    } else if (st.key === 'ended') {
      plan = `<div class="card plan"><div class="card-head"><h2>Your plan</h2>${st.badge}</div>
          <div class="plan-name">${esc(sub.product?.name || 'Live Labels')}</div>
          <p class="muted" style="margin:6px 0 0">Ended on ${fmtDate(sub.ended_at || sub.current_period_end)}. Your settings and logo are still saved in the extension: subscribe again and you're printing straight away.</p></div>
        <div class="card">${planPicker('Welcome back. Pick a plan')}</div>`;
    } else {
      const k = planKeyOf(sub);
      const other = k === 'monthly' ? 'yearly' : 'monthly';
      const nextLabel = st.key === 'ending' ? 'Ends on' : st.key === 'trialing' ? 'Trial ends' : 'Renews on';
      const nextDate = st.key === 'trialing' ? sub.trial_end : sub.current_period_end;
      const switchBtn =
        st.key === 'ending' || st.key === 'past_due'
          ? ''
          : other === 'yearly'
            ? `<button class="btn btn-teal" data-action="switch" data-plan="yearly">Switch to yearly, save ${money(yearlySaving())}</button>`
            : `<button class="btn btn-ghost" data-action="switch" data-plan="monthly">Switch to monthly</button>`;
      plan = `<div class="card plan">
          <div class="card-head"><h2>Your plan</h2>${st.badge}</div>
          <div class="plan-name">${esc(sub.product?.name?.replace(/^Live Labels\s*[–-]\s*/, '') || (k === 'yearly' ? 'Yearly' : 'Monthly'))}</div>
          <div class="plan-price"><b>${money(sub.amount, sub.currency)}</b> / ${sub.recurring_interval === 'year' ? 'year' : 'month'}</div>
          <ul class="plan-meta">
            <li>${nextLabel} <b>${fmtDate(nextDate)}</b>${st.key === 'trialing' ? ` (${daysUntil(nextDate)} days left)` : ''}</li>
            <li>Member since <b>${fmtDate(sub.started_at || sub.created_at)}</b></li>
          </ul>
          <div class="actions">${switchBtn}
            ${st.key === 'ending' ? `<button class="btn btn-teal" data-action="resume">Keep my plan</button>` : `<button class="btn btn-ghost" data-action="cancel">Cancel plan</button>`}
          </div>
        </div>`;
    }

    const key = state.keys.find((x) => x.status === 'granted') || state.keys[0];
    const used = key?.activations?.length || 0;
    const limitN = key?.limit_activations || 0;
    const lastOrder = state.orders[0];
    const tiles = `<div class="grid-3">
        <a class="card stat" href="#license"><div class="k">${icon('key')}License key</div><div class="v">${key ? (key.status === 'granted' ? 'Active' : 'Inactive') : 'None yet'}</div><div class="s">${key ? `${used}${limitN ? ` of ${limitN}` : ''} computer${used === 1 ? '' : 's'} in use` : 'Comes with a plan'}</div></a>
        <a class="card stat" href="#billing"><div class="k">${icon('card')}Last payment</div><div class="v">${lastOrder ? money(lastOrder.total_amount, lastOrder.currency) : '–'}</div><div class="s">${lastOrder ? fmtDate(lastOrder.created_at) : 'No payments yet'}</div></a>
        <a class="card stat" href="#help"><div class="k">${icon('help')}Help</div><div class="v">Setup guides</div><div class="s">Printers, platforms and fixes</div></a>
      </div>`;

    const refer = `<a class="card stat" href="#refer" style="margin-top:16px;display:block"><div class="k">${icon('mail')}Refer a friend</div><div class="v">Give 20%, get 20%</div><div class="s">Your friend gets 20% off 3 months; you get 20% off your next renewal.</div></a>`;
    $('[data-view=overview]').innerHTML = `<div class="page-head"><h1>${first ? `Hi ${esc(first)}` : 'Your account'}</h1><p>${esc(state.me?.email || '')}</p></div>
      ${banner}<div class="stack">${plan}</div>${tiles}${refer}`;
  }

  function renderLicense() {
    const el = $('[data-view=license]');
    const head = `<div class="page-head"><h1>License &amp; computers</h1><p>Your key turns on Live Labels in Chrome. Each key works on a set number of computers.</p></div>`;
    if (state.errors.keys) {
      el.innerHTML = `${head}<div class="card"><div class="notice bad">${icon('alert')}<span>We couldn't load your license keys. Refresh the page to try again.</span></div></div>`;
      return;
    }
    if (!state.keys.length) {
      el.innerHTML = `${head}<div class="card"><div class="empty">${icon('key')}<h3>No license key yet</h3><p>You get a key when you choose a plan. During your free trial you don't need one.</p>
        <div class="actions" style="justify-content:center"><a class="btn btn-primary" href="${esc(checkoutUrl('yearly'))}">Choose a plan</a></div></div></div>`;
      return;
    }
    const cards = state.keys.map((k, i) => {
      const acts = k.activations || [];
      const lim = k.limit_activations || 0;
      const pct = lim ? Math.min(100, Math.round((acts.length / lim) * 100)) : 0;
      const live = k.status === 'granted' && (!k.expires_at || Date.parse(k.expires_at) > Date.now());
      const devices = acts.length
        ? `<ul class="devices">${acts
            .map(
              (a) => `<li><span class="ic">${icon('laptop')}</span><div class="grow"><div class="t">${esc(a.label || 'Live Labels (Chrome)')}</div><div class="s">Activated ${fmtDate(a.created_at)}</div></div>
              <button class="btn btn-danger btn-sm" data-action="deactivate" data-key="${i}" data-activation="${esc(a.id)}">Sign out</button></li>`,
            )
            .join('')}</ul>`
        : `<p class="muted" style="margin:8px 0 0">Not used on any computer yet. Paste the key into the Live Labels side panel to turn it on.</p>`;
      return `<div class="card">
          <div class="card-head"><h2>License key</h2>${live ? '<span class="badge ok">Active</span>' : `<span class="badge bad">${k.status === 'revoked' ? 'Revoked' : 'Inactive'}</span>`}</div>
          <div class="keybox"><code data-keytext="${i}">${esc(k.display_key || '••••')}</code>
            <button class="icon-btn" data-action="reveal" data-key="${i}" aria-label="Show full key" title="Show full key">${icon('eye')}</button>
            <button class="icon-btn" data-action="copy" data-key="${i}" aria-label="Copy key" title="Copy key">${icon('copy')}</button></div>
          <div style="margin-top:22px"><div class="card-head" style="margin:0"><h2 style="font-size:16px">Computers</h2><span class="spacer"></span><span class="muted" style="font-size:14px">${acts.length}${lim ? ` of ${lim}` : ''} in use</span></div>
            ${lim ? `<div class="meter" role="img" aria-label="${acts.length} of ${lim} computers in use"><span style="width:${pct}%"></span></div>` : ''}
            ${devices}
            ${lim && acts.length >= lim ? `<div class="notice warn" style="margin-top:14px">${icon('alert')}<span>All computers are in use. Sign one out to use Live Labels on a new computer.</span></div>` : ''}
          </div>
        </div>`;
    });
    el.innerHTML = `${head}<div class="stack">${cards.join('')}
      <div class="card"><h2>Turn on Live Labels with your key</h2>
        <ol class="steps" style="margin-top:12px"><li>Click <b>Copy</b> above.</li><li>In Chrome, open the <b>Live Labels side panel</b> and go to <b>Subscription</b>.</li><li>Paste the key and click <b>Activate</b>. Labels print straight away.</li></ol>
        <p class="muted" style="font-size:14px;margin:14px 0 0">Changing computers? Sign the old one out here first, or click <b>Remove key</b> in its side panel.</p></div></div>`;
  }

  function renderBilling() {
    const el = $('[data-view=billing]');
    const pm = state.methods[0];
    const card = pm?.card || pm?.method_metadata || pm;
    const pmHtml = pm
      ? `<div class="pm"><span class="brandmark">${esc(card?.brand || pm.type || 'card')}</span><div class="grow"><div style="font-weight:600">•••• ${esc(card?.last4 || '')}</div><div class="muted" style="font-size:14px">${card?.exp_month ? `Expires ${String(card.exp_month).padStart(2, '0')}/${String(card.exp_year).slice(-2)}` : ''}</div></div></div>`
      : `<p class="muted" style="margin:0">No card saved.</p>`;
    const rows = state.orders
      .map(
        (o) => `<tr><td>${fmtDate(o.created_at)}</td><td>${esc(o.description || o.product?.name || 'Live Labels')}</td><td class="num">${money(o.total_amount, o.currency)}</td>
        <td>${o.refunded_amount ? '<span class="badge">Refunded</span>' : o.paid || o.status === 'paid' ? '<span class="badge ok">Paid</span>' : `<span class="badge warn">${esc(o.status)}</span>`}</td>
        <td><button class="btn btn-ghost btn-sm" data-action="invoice" data-order="${esc(o.id)}">${icon('download')}Invoice</button></td></tr>`,
      )
      .join('');
    el.innerHTML = `<div class="page-head"><h1>Billing</h1><p>Your payment method and every invoice. Payments are handled by Polar, our merchant of record.</p></div>
      <div class="stack">
        <div class="card"><div class="card-head"><h2>Payment method</h2><span class="spacer"></span><a class="btn btn-ghost btn-sm" href="${esc(portalUrl())}" target="_blank" rel="noopener">${pm ? 'Update card' : 'Add a card'}</a></div>${pmHtml}</div>
        <div class="card"><div class="card-head"><h2>Invoices</h2></div>
          ${state.errors.orders ? `<div class="notice bad">${icon('alert')}<span>We couldn't load your invoices. Refresh the page to try again.</span></div>` : rows ? `<table class="table"><thead><tr><th>Date</th><th>Description</th><th>Amount</th><th>Status</th><th><span class="sr">Download</span></th></tr></thead><tbody>${rows}</tbody></table>` : `<div class="empty">${icon('card')}<h3>No invoices yet</h3><p>They show up here after your first payment.</p></div>`}
        </div>
      </div>`;
  }

  function renderProfile() {
    const me = state.me || {};
    $('[data-view=profile]').innerHTML = `<div class="page-head"><h1>Profile</h1><p>The name on your invoices and how you sign in.</p></div>
      <div class="stack">
        <form class="card" id="f-profile"><h2>Details</h2>
          <label for="p-name">Name or business name on invoices</label>
          <input id="p-name" type="text" name="billing_name" autocomplete="organization" value="${esc(me.billing_name || me.name || '')}" maxlength="120">
          <label>Email</label>
          <dl class="kv"><dt>Sign-in email</dt><dd>${esc(me.email || '')}</dd><dt>Customer since</dt><dd>${fmtDate(me.created_at)}</dd></dl>
          <div class="actions"><button class="btn btn-teal" type="submit" data-busy="Saving…">Save changes</button></div>
          <p class="muted" style="font-size:14px;margin:12px 0 0">To change your sign-in email, write to <a href="mailto:${esc(C.supportEmail)}">${esc(C.supportEmail)}</a>.</p>
        </form>
        <div class="card"><h2>Security</h2><p class="muted" style="margin:8px 0 16px">Signed in on a shared or lost computer? Sign out on every browser at once.</p>
          <div class="actions" style="margin:0"><button class="btn btn-ghost" data-action="signout">${icon('out')}Sign out</button><button class="btn btn-danger" data-action="signout-all">Sign out everywhere</button></div></div>
      </div>`;
    $('#f-profile').addEventListener('submit', async (e) => {
      e.preventDefault();
      const btn = e.submitter;
      busy(btn, true);
      try {
        state.me = await polar('PATCH', '/v1/customer-portal/customers/me', { billing_name: $('#p-name').value.trim() || null });
        toast('Saved.');
        renderOverview();
      } catch (err) {
        toast(err.message, 'bad');
      } finally {
        busy(btn, false);
      }
    });
  }

  function renderHelp() {
    const links = [
      ['Set up Live Labels for Whatnot', '/whatnot-auto-print-labels.html'],
      ['Set up Live Labels for TikTok Shop LIVE', '/tiktok-shop-live-labels.html'],
      ['eBay Live auction labels', '/ebay-live-auction-labels.html'],
      ['Poshmark Posh Show labels', '/poshmark-posh-show-labels.html'],
      ['Pack your show by box number', '/pack-live-show-by-box-number.html'],
      ['Troubleshooting: printer, blank labels, nothing prints', '/troubleshooting.html'],
      ['Refunds and cancellation', '/refund.html'],
    ];
    $('[data-view=help]').innerHTML = `<div class="page-head"><h1>Help</h1><p>Guides for every platform, and a real person when you need one.</p></div>
      <div class="stack">
        <div class="card"><h2>Guides</h2><ul class="list-links" style="margin-top:8px">${links.map(([t, h]) => `<li><a href="${h}">${icon('help')}${esc(t)}${icon('arrow')}</a></li>`).join('')}</ul></div>
        <div class="card"><h2>Talk to us</h2><p class="muted" style="margin:8px 0 16px">Email us with your printer model and the platform you sell on. We usually reply within a day.</p>
          <a class="btn btn-teal" href="mailto:${esc(C.supportEmail)}?subject=${encodeURIComponent('Live Labels help')}">${icon('mail')}Email support</a></div>
      </div>`;
  }

  // ---------------------------------------------------------------- refer a friend
  function renderRefer() {
    const el = $('[data-view=refer]');
    const head = `<div class="page-head"><h1>Refer a friend</h1><p>Know another live seller? Give them 20% off, and get 20% off yourself.</p></div>`;
    const how = `<ul class="plan-meta" style="margin-top:12px">
        <li>Your friend gets <b>20% off their first 3 months</b> with your code.</li>
        <li>You get <b>20% off your next renewal</b> for every friend who subscribes. Two friends, two renewals at 20% off.</li>
        <li>Your reward is added to your plan automatically within a day of their first payment.</li></ul>`;
    const ref = state.referral;
    if (!ref) {
      el.innerHTML = `${head}<div class="card"><h2>Your referral code</h2>${how}
        <div class="actions"><button class="btn btn-teal" data-action="refcode">Get my referral code</button></div></div>`;
      return;
    }
    const link = new URL(C.plans.monthly.checkout);
    link.searchParams.set('discount_code', ref.code);
    const share = `I use Live Labels to print a label for every sale in my live shows. Get it here: ${C.storeUrl.split('?')[0]} and use my code ${ref.code} for 20% off your first 3 months.`;
    state.referralShare = share;
    el.innerHTML = `${head}<div class="stack">
      <div class="card"><h2>Your referral code</h2>
        <div class="plan-name" style="letter-spacing:2px">${esc(ref.code)}</div>${how}
        <div class="actions">
          <button class="btn btn-teal" data-action="refcopy" data-text="${esc(ref.code)}">${icon('copy')}Copy code</button>
          <button class="btn btn-ghost" data-action="refcopy" data-text="${esc(share)}">${icon('copy')}Copy a message to send</button>
          <button class="btn btn-ghost" data-action="refcopy" data-text="${esc(link.toString())}">${icon('copy')}Copy checkout link</button>
        </div></div>
      <div class="grid-3">
        <div class="card stat"><div class="k">${icon('user')}Friends who subscribed</div><div class="v">${ref.friendsPaid}</div></div>
        <div class="card stat"><div class="k">${icon('card')}Rewards used</div><div class="v">${ref.rewardsGiven}</div><div class="s">20% off a renewal each</div></div>
        <div class="card stat"><div class="k">${icon('check')}Rewards waiting</div><div class="v">${ref.rewardsWaiting}</div><div class="s">${ref.rewardsWaiting ? 'Added to your next renewals' : 'Share your code to earn one'}</div></div>
      </div></div>`;
  }

  function renderAll() {
    renderRefer();
    renderOverview();
    renderLicense();
    renderBilling();
    renderProfile();
    renderHelp();
    const email = state.me?.email || Session.get()?.email || '';
    $('#menu-email').textContent = email;
    $('#avatar').textContent = (state.me?.billing_name || state.me?.name || email || '?').trim()[0]?.toUpperCase() || '?';
  }

  // ================================================================ actions
  const keyAt = (i) => state.keys[Number(i)];

  async function reload(view) {
    await loadData();
    renderAll();
    route(view);
  }

  const actions = {
    async refcode(btn) {
      busy(btn, true);
      try {
        state.referral = await api('/account/referral', { refresh: Session.get()?.refresh });
        renderRefer();
      } catch (err) {
        toast(err.message, 'bad');
      } finally {
        busy(btn, false);
      }
    },
    async refcopy(btn) {
      try {
        await navigator.clipboard.writeText(btn.dataset.text);
        toast('Copied.');
      } catch {
        toast("Couldn't copy. Select the text and copy it yourself.", 'bad');
      }
    },
    async copy(btn) {
      const k = keyAt(btn.dataset.key);
      try {
        await navigator.clipboard.writeText(k.key);
        toast('License key copied.');
      } catch {
        toast("Couldn't copy. Click the eye to show the key, then copy it.", 'bad');
      }
    },
    reveal(btn) {
      const k = keyAt(btn.dataset.key);
      const code = $(`[data-keytext="${btn.dataset.key}"]`);
      const shown = code.textContent === k.key;
      code.textContent = shown ? k.display_key : k.key;
      btn.setAttribute('aria-label', shown ? 'Show full key' : 'Hide key');
    },
    async deactivate(btn) {
      const k = keyAt(btn.dataset.key);
      const ok = await ask({
        title: 'Sign out this computer?',
        body: `<p>Live Labels on that computer stops printing until the key is pasted in again. Use this when you've changed computers or reinstalled Chrome.</p>`,
        confirm: 'Sign out computer',
        danger: true,
        onConfirm: () => polar('POST', '/v1/customer-portal/license-keys/deactivate', { key: k.key, organization_id: C.orgId, activation_id: btn.dataset.activation }, { auth: false }),
      });
      if (!ok) return;
      toast('Computer signed out. Its seat is free.');
      await reload('license');
    },
    async invoice(btn) {
      const order = state.orders.find((o) => o.id === btn.dataset.order);
      const win = window.open('', '_blank');
      busy(btn, true);
      try {
        if (!order.is_invoice_generated) await polar('POST', `/v1/customer-portal/orders/${order.id}/invoice`);
        let url = '';
        for (let i = 0; i < 6 && !url; i++) {
          try {
            url = (await polar('GET', `/v1/customer-portal/orders/${order.id}/invoice`)).url;
          } catch (err) {
            if (i === 5) throw err;
            await new Promise((r) => setTimeout(r, 1200));
          }
        }
        if (win) win.location.href = url;
        else location.href = url;
      } catch (err) {
        win?.close();
        toast(err.message || "Couldn't get the invoice. Try again in a minute.", 'bad');
      } finally {
        busy(btn, false);
      }
    },
    async switch(btn) {
      const sub = currentSub();
      const plan = btn.dataset.plan;
      const p = C.plans[plan];
      const ok = await ask({
        title: plan === 'yearly' ? 'Switch to yearly?' : 'Switch to monthly?',
        body:
          plan === 'yearly'
            ? `<p>You'll pay <b>${p.price} a year</b> instead of ${C.plans.monthly.price} a month: two months free. The days left on your current month are credited, and the rest is charged now.</p>`
            : `<p>You'll pay <b>${p.price} a month</b>. The time left on your yearly plan is credited to your account.</p>`,
        confirm: plan === 'yearly' ? 'Switch and save' : 'Switch to monthly',
        onConfirm: () => polar('PATCH', `/v1/customer-portal/subscriptions/${sub.id}`, { product_id: p.productId }),
      });
      if (!ok) return;
      toast(`You're on the ${plan} plan now.`);
      await reload('overview');
    },
    async resume() {
      const sub = currentSub();
      try {
        await polar('PATCH', `/v1/customer-portal/subscriptions/${sub.id}`, { cancel_at_period_end: false });
        toast('Your plan continues. Nothing else changes.');
        await reload('overview');
      } catch (err) {
        toast(err.message, 'bad');
      }
    },
    async cancel() {
      const sub = currentSub();
      const monthly = planKeyOf(sub) === 'monthly';
      const reasons = [
        ['unused', "I'm not doing live shows right now"],
        ['too_expensive', "It's too expensive"],
        ['missing_features', "It's missing something I need"],
        ['too_complex', 'It was hard to set up or use'],
        ['low_quality', "Labels didn't print reliably"],
        ['switched_service', 'I switched to another tool'],
        ['other', 'Something else'],
      ];
      const fd = await ask({
        title: 'Before you go',
        body: `<p>What's the main reason? It's optional, and it helps us make Live Labels better.</p>
          <div class="radio-list">${reasons.map(([v, t], i) => `<label><input type="radio" name="reason" value="${v}">${esc(t)}</label>`).join('')}</div>
          <label for="c-comment" style="margin-top:4px">Anything else? <span class="muted" style="font-weight:400">(optional)</span></label>
          <textarea id="c-comment" name="comment" maxlength="1000"></textarea>`,
        confirm: 'Continue',
        cancel: 'Keep my plan',
      });
      if (!fd) return;
      const reason = fd.get('reason') || 'other';
      const comment = String(fd.get('comment') || '').trim();
      const end = fmtDate(sub.current_period_end);

      // One relevant offer, then the cancel itself.
      let offer = '';
      if (reason === 'too_expensive' && monthly) offer = `<div class="notice">${icon('card')}<div class="grow"><b>Pay less with yearly.</b> ${C.plans.yearly.price}/year works out to ${money(Math.round(centsOf(C.plans.yearly.price) / 12))} a month, two months free.</div><button class="btn btn-teal btn-sm" type="button" data-offer="yearly">Switch to yearly</button></div>`;
      else if (['too_complex', 'low_quality', 'missing_features'].includes(reason)) offer = `<div class="notice">${icon('mail')}<div class="grow"><b>Let us fix it first.</b> Most printer problems take one email to sort out. Tell us your printer and platform.</div><a class="btn btn-teal btn-sm" href="mailto:${esc(C.supportEmail)}?subject=${encodeURIComponent('Help before I cancel Live Labels')}">Email us</a></div>`;
      else if (reason === 'unused') offer = `<div class="notice">${icon('help')}<div class="grow"><b>Taking a break?</b> Your labels, logo and settings stay saved in the extension. Subscribe again any time and you're printing straight away.</div></div>`;

      const confirmed = ask({
        title: 'Cancel your plan?',
        body: `${offer}<p>Your plan stays active until <b>${end}</b>, and labels keep printing until then. You won't be charged again. You can undo this any time before ${end}.</p>`,
        confirm: `Cancel on ${end}`,
        cancel: 'Keep my plan',
        danger: true,
        onConfirm: () => polar('PATCH', `/v1/customer-portal/subscriptions/${sub.id}`, { cancel_at_period_end: true, cancellation_reason: reason, ...(comment ? { cancellation_comment: comment } : {}) }),
      });
      $('#dialog [data-offer]')?.addEventListener('click', () => {
        $('#dialog').close();
        actions.switch({ dataset: { plan: 'yearly' } });
      });
      if (!(await confirmed)) return;
      toast(`Cancelled. Labels keep printing until ${end}.`);
      await reload('overview');
    },
    signout() {
      Session.clear();
      location.hash = '';
      showAuth();
    },
    async 'signout-all'(btn) {
      const ok = await ask({
        title: 'Sign out everywhere?',
        body: '<p>Every browser signed in to your account is signed out, this one included. Live Labels keeps printing on your computers: this only affects this website.</p>',
        confirm: 'Sign out everywhere',
        danger: true,
        onConfirm: () => api('/session/revoke-all', { refresh: Session.get()?.refresh }),
      });
      if (!ok) return;
      Session.clear();
      showAuth('You are signed out on every browser.');
    },
  };

  function bindApp() {
    document.addEventListener('click', (e) => {
      const btn = e.target.closest('[data-action]');
      if (!btn || !actions[btn.dataset.action]) return;
      e.preventDefault();
      closeMenu();
      actions[btn.dataset.action](btn);
    });
    const menuBtn = $('#menu-btn');
    menuBtn.addEventListener('click', () => {
      const open = menuBtn.getAttribute('aria-expanded') === 'true';
      menuBtn.setAttribute('aria-expanded', String(!open));
      $('#menu-list').hidden = open;
    });
    document.addEventListener('click', (e) => { if (!e.target.closest('.menu')) closeMenu(); });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') closeMenu(); });
    window.addEventListener('hashchange', () => route());
  }

  function closeMenu() {
    $('#menu-btn').setAttribute('aria-expanded', 'false');
    $('#menu-list').hidden = true;
  }

  const VIEWS = ['overview', 'license', 'billing', 'refer', 'profile', 'help'];
  const TITLES = { overview: 'Your account', license: 'License & computers', billing: 'Billing', refer: 'Refer a friend', profile: 'Profile', help: 'Help' };
  function route(force) {
    if ($('#app').hidden) return;
    const v = force || (VIEWS.includes(location.hash.slice(1)) ? location.hash.slice(1) : 'overview');
    $$('[data-view]').forEach((s) => (s.hidden = s.dataset.view !== v));
    $$('.sidenav a').forEach((a) => (a.dataset.tab === v ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current')));
    document.title = `${TITLES[v]} | Live Labels`;
    if (!force) $('#main-app').focus({ preventScroll: true });
    window.scrollTo({ top: 0 });
  }

  // ================================================================ boot
  async function loadApp({ welcome = false } = {}) {
    $('#loading').hidden = false;
    try {
      await loadData();
    } catch (err) {
      if (err.status === 401) {
        Session.clear();
        return showAuth('Your session ended. Please sign in again.');
      }
      $('#loading').hidden = true;
      return showAuth(err.message);
    }
    $('#auth').hidden = true;
    $('#app').hidden = false;
    $('#loading').hidden = true;
    renderAll();
    route();
    if (welcome) toast('Welcome to Live Labels. Your account is ready.');
  }

  bindAuth();
  bindApp();
  if (C.api && Session.get()) loadApp();
  else showAuth();
})();
