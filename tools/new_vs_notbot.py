import sys; sys.path.insert(0, 'tools')
from guide_page import build, write

slug = 'live-labels-vs-notbot.html'
answer = ("Live Labels is a Chrome extension: it runs in the Chrome you already use, costs $10/month or $99/year after a free "
          "trial with no card, and prints a box number for each buyer. NotBot is a desktop app for Mac and Windows with its own "
          "browser, costs $30/month after a 7-day trial that needs a card, and adds District, Buy It Now on eBay Live and "
          "Poshmark, card-break labels and show reports.")
N = 'https://mellowstate.com/notbot'
NP = 'https://docs.mellowtools.com/notbot/reference/platforms/'
NA = 'https://docs.mellowtools.com/notbot/get-started/create-account/'
NM = 'https://docs.mellowtools.com/notbot/printing/print-modes/'
NC = 'https://docs.mellowtools.com/notbot/printing/chrome-tabs/'
NS = 'https://docs.mellowtools.com/notbot/labels/label-sizes/'
rows = [
 ("What it is", "Chrome extension with a side panel", f'Desktop app with a built-in browser; running the show in Chrome is a beta option (<a href="{NC}">docs</a>)'),
 ("Computers", "Any computer with Chrome", f'macOS 12 or later, Windows 10 or 11 (<a href="{N}">notbot</a>)'),
 ("Price", "$10/month or $99/year, unlimited labels", f'$30/month, no per-label fees; no yearly plan shown (<a href="{N}">notbot</a>)'),
 ("Cost for a year", "$99 (yearly) or $120 (monthly)", "$360 (monthly)"),
 ("Free trial", "14 days or your first 3 show days, whichever is longer; no card", f'7 days; a credit or debit card is needed, charged when the trial ends (<a href="{NA}">docs</a>)'),
 ("Account to start", "No; a license key after you subscribe", f'Yes, an account with an active trial or subscription (<a href="{NA}">docs</a>)'),
 ("Whatnot", "Auction wins and sales", f'Full support, including accepted offers, giveaways, payment-failure labels and raids (<a href="{NP}">docs</a>)'),
 ("TikTok Shop", "Auction wins and sales from the streamer dashboard", f'Auction wins, Buy It Now purchases, failed payments; no giveaways or accepted offers (<a href="{NP}">docs</a>)'),
 ("eBay Live", "Auctions; Buy It Now not read yet", f'Auctions, Buy It Now, flash sales, failed payments, raids; no giveaways (<a href="{NP}">docs</a>)'),
 ("Poshmark", "Posh Show auctions; Buy Now and giveaways not read yet", f'Auctions, Buy Now sales, giveaways; no payment failures (<a href="{NP}">docs</a>)'),
 ("Other sites", "Palmstreet (beta); you can add other live-selling sites in Settings", f'District (<a href="{NP}">docs</a>)'),
 ("Per-buyer grouping", "A box number per buyer on every label, automatically", f'Buyer numbers; print modes for an item label per sale, a box label per buyer, or both (<a href="{NM}">docs</a>)'),
 ("What prints", "Lot number, buyer, item, price, box number, date, header text and your logo (each optional)", f'Item labels with item, buyer and sale type; box labels with box number and username (<a href="{NM}">docs</a>)'),
 ("Label sizes", "2″ × 1″ up to 4″ × 6″, or custom", f'1×1, 2×1, 1×3, 2×3 (default), 4×6 (<a href="{NS}">docs</a>)'),
 ("Printers", "USB and Bluetooth straight from Chrome; any installed printer through Chrome's print dialog; QZ Tray or PrintNode optional", f'Any printer the computer can print to (<a href="https://mellowstate.com/notbot/faq">FAQ</a>)'),
 ("Extras", "Show controls (beta) from hotkeys or a Stream Deck; auto-print of downloaded shipping labels; sale messages read in 7 languages", f'Card-break spot labels, giveaway log, CSV/PDF reports, read chat aloud, winner popups (<a href="{N}">notbot</a>)'),
 ("Where your sales are kept", "In your browser; no ads, analytics or tracking", f'On your computer; cloud sync is off until you turn it on (<a href="https://docs.mellowtools.com/notbot/account/privacy/">docs</a>)'),
]
table = '<table>\n<tr><th></th><th>Live Labels</th><th>NotBot</th></tr>\n' + ''.join(
    f'<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td></tr>\n' for a, b, c in rows) + '</table>\n'
body = '<h2>Side by side</h2>\n' + table + f'''
<p class="small">NotBot facts are from NotBot's own website and help docs, checked December 7, 2026 (docs updated December 2, 2026, for NotBot 1.4.9 and later). Prices in US dollars before tax.</p>

<h2>Which one fits you</h2>
<ul>
<li><strong>Live Labels</strong> if you want the lowest price with unlimited labels, nothing to download or sign up for, a trial without a card, your logo and a box number on every label, or you sell from a Chromebook or a Linux computer.</li>
<li><strong>NotBot</strong> if you sell on District, need Buy It Now labels on eBay Live or Poshmark, run Whatnot card breaks and want spot labels, or want show reports and a desktop app with its own browser.</li>
</ul>

<h2>What it costs over a year</h2>
<p>Live Labels costs $99 a year on the yearly plan, or $120 paying monthly. NotBot costs $360 a year at $30 a month; its site shows no yearly plan. Neither charges per label.</p>

<h2>Switching from NotBot to Live Labels</h2>
<ol>
<li>Add Live Labels to Chrome. The side panel asks where you sell live and walks you through it.</li>
<li>Run the printer setup wizard with the printer you already use. Test prints are always free.</li>
<li>Open your show in Chrome on the same computer and turn on Auto-print.</li>
<li>Before your first show, run the 2-minute test on any live show: it shows sales coming in and prints nothing.</li>
</ol>
'''
faq = [
 ("What is the difference between Live Labels and NotBot?", "Live Labels is a Chrome extension that costs $10/month or $99/year after a free trial of 14 days or your first 3 show days, with no card. NotBot is a desktop app for Mac and Windows with its own browser that costs $30/month after a 7-day trial that needs a card."),
 ("Is Live Labels cheaper than NotBot?", "Yes. Live Labels is $99 a year or $10 a month; NotBot is $30 a month, or $360 a year. Both have unlimited labels."),
 ("Does Live Labels support District?", "Not as a built-in site. Live Labels has built-in support for Whatnot, TikTok Shop, eBay Live and Poshmark, with Palmstreet in beta, and you can add other live-selling sites in Settings."),
 ("Does Live Labels need a desktop app?", "No. It runs inside Chrome on any computer. Labels print straight from Chrome to USB and Bluetooth label printers, or to any installed printer through Chrome's print dialog."),
 ("Can I use the same printer I used with NotBot?", "Usually yes. Live Labels has built-in settings for KNAON, JADENS, Nelko, Rongta, Phomemo, MUNBYN, POLONO, iDPRT, Rollo, Arkscan, Zebra, DYMO and Brother QL, and any printer installed on your computer works through Chrome's print dialog."),
 ("Is Live Labels affiliated with NotBot or MellowState?", "No. Live Labels is made by Element 79/47, LLC. NotBot is made by MellowState. Live Labels is also not affiliated with Whatnot, TikTok, eBay or Poshmark."),
]
src = f'''<h2>Sources</h2><ul class="small"><li><a href="{N}">NotBot product page</a></li><li><a href="{NA}">NotBot docs: create your account and start your free trial</a></li><li><a href="{NP}">NotBot docs: platform support</a></li><li><a href="{NM}">NotBot docs: print modes</a></li><li><a href="{NS}">NotBot docs: label sizes</a></li><li><a href="{NC}">NotBot docs: run your show in Chrome (beta)</a></li><li><a href="https://docs.mellowtools.com/notbot/account/privacy/">NotBot docs: privacy</a></li></ul>
'''
page = build(slug, "Live Labels vs NotBot: Price and Features (2026)",
  "Live Labels vs NotBot",
  "Live Labels vs NotBot for Whatnot, TikTok Shop, eBay Live and Poshmark sellers: $10/month vs $30/month, Chrome extension vs desktop app, trials and platforms.",
  "Live Labels vs NotBot: price and features (2026) | Live Labels",
  answer, body + src, faq, "2026-12-07", "December 7, 2026", "Live Labels vs NotBot")
write(slug, page, more=[('live-labels-alternatives.html', 'Live Labels vs Hot-Label, NotBot, WhatLabels and BundleLive'), ('live-labels-vs-hot-label.html', 'Live Labels vs Hot-Label'), ('label-printers-for-live-selling.html', 'Label printers for live selling'), ('troubleshooting.html', 'Live Labels troubleshooting'), ('whatnot-auto-print-labels.html', 'How to auto-print labels during a Whatnot live show'), ('./', 'Live Labels home: features, printers and pricing')])
