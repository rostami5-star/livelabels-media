import sys; sys.path.insert(0, 'tools')
from guide_page import build, write

slug = 'best-label-printers-for-whatnot.html'
W1 = 'https://help.whatnot.com/hc/articles/39141311489421'
answer = ("The best label printer for Whatnot is a thermal printer that prints from a computer, not only from a phone app. "
          "A 4-inch thermal printer prints Whatnot's 4 × 6 shipping labels and can also print small sorting labels for each sale. "
          "Below are the printers Live Labels has built-in settings for, with no rankings.")
body = f'''
<h2>What a Whatnot seller prints</h2>
<p>Most Whatnot sellers print two kinds of label. <strong>Shipping labels</strong> come from Whatnot after the sale, as PDFs in two sizes: 8.5 × 11 inches for standard printers and 4 × 6 inches for thermal label printers. Whatnot's help center suggests a thermal printer if you ship regularly, and bulk label generation is done on whatnot.com, not in the app (<a href="{W1}">Whatnot help</a>).</p>
<p><strong>Sorting labels</strong> go on each item as it sells during the show, so you know whose it is when you pack. They are small: 2″ × 1″ and 2.25″ × 1.25″ are common. Live Labels prints one for every sale with the lot number, buyer, item, price, box number and your logo, at any size from 2″ × 1″ up to 4″ × 6″. See <a href="whatnot-sorting-labels-vs-shipping-labels.html">sorting labels vs shipping labels</a> for the difference.</p>

<h2>Printers with built-in settings</h2>
<p>These are the printer types in the Live Labels setup wizard, in the order the wizard lists them. It is not a ranking. The wizard picks settings from the printer's name, prints test labels so you can confirm, and switches to the next printer language if a printer prints code instead of a label.</p>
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
<p>USB and Bluetooth label printers can print straight from Chrome with no extra software. Any printer installed on your computer also works through Chrome's print dialog. On Windows, a printer's own driver often holds the USB connection; Live Labels then says Chrome can't use the printer directly, and you print through Chrome's print dialog or QZ Tray instead. The full connection table is on <a href="label-printers-for-live-selling.html">label printers for live selling</a>.</p>

<h2>Printers that won't work from a computer</h2>
<p>Some mini label makers only print from their own phone app, for example the Phomemo D30 and NIIMBOT models. A computer can't send them anything, so no Chrome extension can print to them, Live Labels included. Phomemo also makes 4″ printers and models such as the M110 and M220 that have a computer driver; those are in the table above. Before you buy, check that the maker offers a Windows or Mac driver, or that the printer connects over USB.</p>
<p>Whatnot runs in a browser on a computer as well as in its app. Live Labels is a Chrome extension, so it needs Chrome on a computer; it doesn't run on phones or tablets.</p>

<h2>One printer or two</h2>
<p><strong>One 4-inch printer.</strong> A 4″ thermal printer prints Whatnot's 4 × 6 shipping labels. For sorting labels you either load a smaller roll, if the printer takes one, or print sorting labels on 4 × 6 stock. Swapping rolls between the show and packing is the trade-off. Check your printer's manual for the narrowest roll it takes.</p>
<p><strong>Two printers.</strong> Many sellers keep a small-roll printer for sorting labels during the show and a 4″ printer for shipping labels afterwards, so nothing gets swapped. In Live Labels you pick the sorting-label printer in the setup wizard; Whatnot's shipping-label PDFs print from your computer as usual. If you print through PrintNode, Live Labels can also send downloaded shipping-label PDFs to the printer automatically.</p>
<p>Whichever you choose, run Live Labels' test before your first show: you watch a show, see the sales it catches, and nothing prints.</p>
'''
faq = [
 ("What is the best label printer for Whatnot?", "One that prints from a computer and takes the label sizes you need. A 4-inch thermal printer covers Whatnot's 4 × 6 shipping labels; a small-roll printer is handy for sorting labels during the show. Live Labels has built-in settings for the brands listed on this page, but this page doesn't rank them."),
 ("Does Whatnot require a thermal printer?", "No. Whatnot offers shipping labels as 8.5 × 11 inch PDFs for standard printers and 4 × 6 inch PDFs for thermal label printers, and suggests a thermal printer if you ship regularly."),
 ("Can I use a Phomemo D30 or NIIMBOT for Whatnot labels?", "Not with a computer. Those mini label makers only print from their phone app, so a Chrome extension can't reach them. Phomemo's 4″ models and the M110 / M220 with a computer driver do work with Live Labels."),
 ("What size should Whatnot sorting labels be?", "Small enough for your smallest item. 2″ × 1″ and 2.25″ × 1.25″ are common. Live Labels prints any size from 2″ × 1″ up to 4″ × 6″, or a custom size."),
 ("My printer isn't on the list. Will it work?", "Probably, if it prints from a computer. Choose “Other thermal label printer” in the setup wizard: it starts with TSPL and tries EPL, ZPL, ESC/POS and the printer's driver until a test label prints."),
 ("Is Live Labels made by Whatnot or a printer brand?", "No. Live Labels is an independent Chrome extension and is not affiliated with, endorsed by or sponsored by Whatnot, TikTok, eBay or Poshmark, or by any printer maker."),
]
src = f'<h2>Sources</h2><ul class="small"><li><a href="{W1}">Whatnot help: Generate and print shipping labels</a></li><li>Live Labels setup wizard printer list (extension code, lib/printers.js)</li></ul>\n'
fig = '<img class="wide" src="img/store-printers.webp" alt="Live Labels printer setup wizard next to the label printer brands with built-in settings" width="1280" height="800" fetchpriority="high">\n'
page = build(slug, "Best Label Printers for Whatnot Sellers (2026) | Live Labels",
  "Best label printers for Whatnot sellers (2026)",
  "Which label printers work for Whatnot sorting and shipping labels, which mini printers can't print from a computer, and whether to use one printer or two.",
  "Best label printers for Whatnot sellers (2026) | Live Labels",
  answer, body + src, faq, "2026-12-09", "December 9, 2026", "Best label printers for Whatnot", figure=fig)
write(slug, page, more=[('label-printers-for-live-selling.html', 'Label printers for live selling'), ('whatnot-sorting-labels-vs-shipping-labels.html', 'Whatnot sorting labels vs shipping labels'), ('whatnot-auto-print-labels.html', 'How to auto-print labels during a Whatnot live show'), ('troubleshooting.html', 'Live Labels troubleshooting'), ('./', 'Live Labels home: features, printers and pricing')])
