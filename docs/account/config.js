// Live Labels account settings. Public values only: no secrets belong here.
window.LL_ACCOUNT = {
  // The account sign-in Worker (btc-arb: live-label-printer/server/account-worker.js).
  // Empty = not deployed yet: the page sends customers to Polar's portal instead.
  api: 'https://account.livelabels.app',
  polarApi: 'https://api.polar.sh',
  // Polar API version to ask for (Polar-Version header), by day: 2026-10 until
  // Polar's January 11, 2027 switch, then 2027-01. The same list as
  // live-label-printer/lib/polar-version.js in btc-arb: change both together.
  polarVersions: [
    { version: '2026-10', from: 0 },
    { version: '2027-01', from: Date.UTC(2027, 0, 12) },
  ],
  orgId: '04fd2898-9fc5-461d-baac-1b0e2321b375',
  portalUrl: 'https://polar.sh/element7947/portal',
  plans: {
    monthly: { productId: '1e69b3c1-5da3-44a2-8e5c-414f78bd5c8d', price: '$10', per: 'month', checkout: 'https://buy.polar.sh/polar_cl_7AIywQsu2oeDLl5EMPt2aUnLgxOxiwBd0dciI3y0zHQ' },
    yearly: { productId: 'b42c01ad-dd79-4f3e-a271-e41dfbc6fec1', price: '$99', per: 'year', checkout: 'https://buy.polar.sh/polar_cl_FI9aiUz8OF2OvsNqYWl15f9xqzfhufBce9FPO3bQy0q', note: '2 months free' },
  },
  storeUrl: 'https://chromewebstore.google.com/detail/cecmkcfgmebadhpbkjlhcmnnokbjkfke?utm_source=website&utm_medium=account&utm_campaign=site',
  supportEmail: 'info@element7947.com',
};
