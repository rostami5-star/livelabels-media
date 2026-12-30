import sys; sys.path.insert(0, 'tools')
from guide_page import build, write

slug = 'ebay-label-printer.html'
E_PRINT = 'https://www.ebay.com/help/selling/shipping-items/labels-packaging-tips/buying-printing-shipping-labels?id=4157'
E_LIVE = 'https://www.ebay.com/help/selling/ebay-live/livestream-selling-ebay-live?id=5762'

answer = ("The best label printer for eBay is a 4-inch thermal printer that prints from your computer. "
          "eBay sells shipping labels in 4 × 6 inch, 8 × 11 inch and, for USPS, 2 × 7 inch formats, and a 4-inch printer "
          "handles the 4 × 6 one. Below are the printers Live Labels has built-in settings for, with no rankings.")

body = f'''
<h2>Printers that work</h2>
<p>eBay says you can print a shipping label on your home printer or on a label printer. When you buy a label on eBay you choose a print format: <strong>8 × 11 in, 4 × 6 in, or 2 × 7 in</strong> (the last one for USPS only). Pick the format before you buy, because eBay says the label size can only be changed before the label is purchased (<a href="{E_PRINT}">eBay help: printing and canceling shipping labels</a>).</p>
<p>A regular inkjet or laser printer prints the 8 × 11 in format. A 4-inch thermal label printer prints the 4 × 6 in format with no ink and no cutting, which is why it suits sellers who ship often. The same thermal printer can also print small sorting labels, if you sell on eBay Live.</p>
<p>These are the printer types in the Live Labels setup wizard, in the order the wizard lists them. It is not a ranking. The wizard picks settings from the printer's name, prints test labels so you can confirm, and tries the next printer language if a printer prints code instead of a label.</p>
<table>
<tr><th>Printer (as named in the wizard)</th><th>How Live Labels prints to it first</th></tr>
<tr><td>KNAON (Y41 and others)</td><td>TSPL; default label size 2″ × 1″</td></tr>
<tr><td>JADENS, Rongta, MUNBYN, POLONO</td><td>TSPL</td></tr>
<tr><td>Nelko (PL70e and other 4″ models)</td><td>TSPL</td></tr>
<tr><td>Phomemo (PM-241, D520 and other 4″ models)</td><td>TSPL, then ESC/POS, then the printer's driver</td></tr>
<tr><td>Mini label makers with a computer driver (Phomemo M110 / M220 and similar)</td><td>The printer's driver</td></tr>
<tr><td>Arkscan (2054A), iDPRT</td><td>TSPL</td></tr>
<tr><td>Itari, Vretti, OFFNOVA, MFLABEL, BESTEASY</td><td>TSPL</td></tr>
<tr><td>Xprinter, BEEPRT, Gainscha, HPRT, TSC</td><td>TSPL</td></tr>
<tr><td>Rollo</td><td>The printer's driver, then TSPL, then EPL</td></tr>
<tr><td>Zebra LP / TLP 2844 (older)</td><td>EPL</td></tr>
<tr><td>Zebra ZD, GK, GX, GC, ZP</td><td>ZPL</td></tr>
<tr><td>DYMO LabelWriter</td><td>The printer's driver</td></tr>
<tr><td>Brother QL</td><td>The printer's driver; default label size 62 × 29 mm</td></tr>
<tr><td>Receipt-style label printers (ESC/POS)</td><td>ESC/POS, then TSPL, then the driver</td></tr>
<tr><td>Other thermal label printers</td><td>TSPL, then the other languages</td></tr>
<tr><td>Inkjet, laser or anything else</td><td>The printer's driver, through Chrome's print dialog</td></tr>
</table>
<p><strong>Printers that won't work from a computer.</strong> Some mini label makers only print from their own phone app, for example the Phomemo D30 and NIIMBOT models. A computer can't send them anything, so no Chrome extension can print to them, Live Labels included. Before you buy, check that the maker offers a Windows or Mac driver, or that the printer connects over USB.</p>
<p><strong>On Windows</strong>, a printer's own driver often holds the USB connection. Live Labels then says Chrome can't use the printer directly, and you print through Chrome's print dialog or QZ Tray instead. More on connections: <a href="label-printers-for-live-selling.html">label printers for live selling</a>.</p>

<h2>Shipping labels vs eBay Live sorting labels</h2>
<p><strong>A shipping label</strong> carries the postage and the buyer's address, and you buy it from eBay. For eBay Live, eBay says paid orders show as “Paid – wait to ship” for 8 hours after the show's scheduled start time. After that they move to “Awaiting Shipment” in Seller Hub, where you can combine orders and print shipping labels (<a href="{E_LIVE}">eBay help: livestream selling with eBay Live</a>). You can reprint a label at no extra cost within 7 days of buying it, and cancel an unused USPS, FedEx or UPS label within 28 days (<a href="{E_PRINT}">eBay help</a>).</p>
<p><strong>A sorting label</strong> goes on the item the moment it sells in the show, so you know whose it is when you pack hours later. Live Labels prints one for each eBay Live auction that ends, with the lot number, the winner, the item, the winning bid, a box number and your logo. A buyer's first win gets the next free box number and every later win in the show gets the same one, so each box holds one buyer's items. <strong>Buy It Now sales on eBay Live are not read yet</strong>; print those from “Print a label by hand” in the side panel. Live Labels does not buy or print postage.</p>
<p>The two fit together: sort during the show with sorting labels, then pack box by box and add the shipping label from Seller Hub. If you print through PrintNode, Live Labels can also send a downloaded shipping-label PDF to the printer automatically (the option “Also auto-print downloaded shipping-label PDFs” in the side panel). With other print methods, Live Labels shows a notice to open the downloaded file and print it. The full difference is on <a href="whatnot-sorting-labels-vs-shipping-labels.html">sorting labels vs shipping labels</a>.</p>

<h2>Turning on eBay Live and best sizes</h2>
<ol>
<li><strong>Set up the printer.</strong> Add Live Labels to Chrome and run the setup wizard: pick your printer, pick a label size and print a test label.</li>
<li><strong>Pick eBay Live.</strong> When the side panel asks where you sell, choose eBay Live and allow Chrome to read ebay.com.</li>
<li><strong>Open your show.</strong> Open your own show's page on ebay.com in Chrome on your computer (the page your buyers watch) and keep that tab open while you sell. If it was already open, reload it once.</li>
<li><strong>Test first.</strong> Press “Start test” under “Test before your first show” and watch any eBay Live show for about 2 minutes. You see the sales it catches, and nothing prints.</li>
<li><strong>Go live with Auto-print on.</strong> Each auction that ends prints a sorting label.</li>
</ol>
<p><strong>Sizes.</strong> For eBay shipping labels, 4 × 6 in is the thermal-printer format. For sorting labels, small is better: 2″ × 1″ and 2.25″ × 1.25″ are common, and Live Labels prints any size from 2″ × 1″ up to 4″ × 6″, or a custom size. With one 4-inch printer you either swap to a smaller roll for the show, if the printer takes one, or print sorting labels on 4 × 6 stock. With two printers, keep the small roll in one for the show and 4 × 6 labels in the other for shipping. The full eBay Live setup is in <a href="ebay-live-auction-labels.html">print a label for every eBay Live auction</a>, and <a href="how-to-sell-on-ebay-live.html">how to sell on eBay Live</a> covers getting started on eBay's side.</p>
'''

howto = ("How to print sorting labels for eBay Live with Live Labels", [
 ("Set up the printer", "Add Live Labels to Chrome and run the setup wizard: pick your printer, pick a label size and print a test label."),
 ("Pick eBay Live", "When the side panel asks where you sell, choose eBay Live and allow Chrome to read ebay.com."),
 ("Open your show", "Open your own show's page on ebay.com in Chrome on your computer and keep that tab open while you sell. Reload it once if it was already open."),
 ("Test first", "Press Start test under Test before your first show and watch any eBay Live show for about 2 minutes. Nothing prints."),
 ("Go live with Auto-print on", "Each auction that ends prints a sorting label with the lot, winner, item, winning bid and box number."),
])

faq = [
 ("What label printer do I need for eBay?", "Any printer that prints from your computer can print eBay shipping labels in the 8 × 11 in format. A 4-inch thermal label printer prints the 4 × 6 in format with no ink. This page lists the thermal printers Live Labels has built-in settings for, without ranking them."),
 ("What size are eBay shipping labels?", "When you buy a label, eBay offers 8 × 11 in, 4 × 6 in, or 2 × 7 in for USPS only. Choose the size before you buy: eBay says it can't be changed after the label is purchased."),
 ("Can I use a Phomemo D30 or NIIMBOT for eBay labels?", "Not from a computer. Those mini label makers only print from their phone app, so a Chrome extension can't reach them. Phomemo's 4″ models and the M110 / M220 with a computer driver do work with Live Labels."),
 ("Does Live Labels print eBay shipping labels?", "No. Live Labels prints sorting labels during eBay Live shows and doesn't buy postage. You buy shipping labels from eBay. If you print through PrintNode, Live Labels can send a downloaded shipping-label PDF to your printer automatically; otherwise it shows a notice to open and print the file."),
 ("Does Live Labels read Buy It Now sales on eBay Live?", "Not yet. It prints a label for each eBay Live auction that ends. Print Buy It Now sales by hand from the side panel."),
 ("Is Live Labels made by eBay?", "No. Live Labels is an independent Chrome extension made by Element 79/47, LLC. It is not affiliated with, endorsed by or sponsored by Whatnot, TikTok, eBay or Poshmark, or by any printer maker."),
]

src = (f'<h2>Sources</h2><ul class="small">'
       f'<li><a href="{E_PRINT}">eBay help: Printing and canceling shipping labels</a></li>'
       f'<li><a href="{E_LIVE}">eBay help: Livestream selling with eBay Live</a></li>'
       '<li>Live Labels setup wizard printer list and eBay Live steps (extension code, lib/printers.js and lib/onboarding.js)</li></ul>\n')
fig = '<img class="wide" src="img/store-printers.webp" alt="Live Labels printer setup wizard next to the label printer brands with built-in settings" width="1280" height="800" fetchpriority="high">\n'

page = build(slug, "Best Label Printer for eBay Sellers: Shipping and eBay Live",
  "Best label printer for eBay sellers: shipping and eBay Live",
  "Which label printers work for eBay shipping labels and eBay Live sorting labels, eBay's label sizes, and how to set up a printer for eBay Live.",
  "Best label printer for eBay sellers: shipping and eBay Live | Live Labels",
  answer, body + src, faq, "2026-12-30", "December 30, 2026", "Best label printer for eBay", figure=fig, howto=howto)
write(slug, page)
