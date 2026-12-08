import sys; sys.path.insert(0, 'tools')
from guide_page import build, write

slug = 'label-printers-for-live-selling.html'
answer = ("Almost any thermal label printer works for live-sale labels, including the 4-inch shipping printers many sellers "
          "already own. Live Labels prints to USB and Bluetooth label printers straight from Chrome, and to any printer installed "
          "on your computer through Chrome's print dialog. Its setup wizard has built-in settings for the printers below.")
rows = [
 ("KNAON (Y41 and others)", "TSPL", "Default label size 2″ × 1″"),
 ("JADENS", "TSPL", ""),
 ("Nelko (PL70e and other 4″ models)", "TSPL", ""),
 ("Rongta", "TSPL", ""),
 ("Phomemo (PM-241, D520 and other 4″ models)", "TSPL", "Then ESC/POS, then the printer's driver"),
 ("Phomemo M110 / M220 and other mini label makers", "Driver", "Install the maker's computer driver; prints through Chrome's print dialog"),
 ("MUNBYN", "TSPL", ""),
 ("POLONO", "TSPL", ""),
 ("Arkscan (2054A)", "TSPL", ""),
 ("iDPRT", "TSPL", ""),
 ("Itari, Vretti, OFFNOVA, MFLABEL, BESTEASY", "TSPL", ""),
 ("Xprinter, BEEPRT, Gainscha, HPRT, TSC", "TSPL", ""),
 ("Rollo", "Driver", "Then TSPL, then EPL"),
 ("Zebra ZD, GK, GX, GC, ZP", "ZPL", ""),
 ("Zebra LP / TLP 2844 (older)", "EPL", ""),
 ("DYMO LabelWriter", "Driver", ""),
 ("Brother QL", "Driver", "Default label size 62 × 29 mm"),
 ("Receipt-style label printers", "ESC/POS", "Then TSPL, then the printer's driver"),
 ("Any other thermal label printer", "TSPL", "The wizard tries the other languages if needed"),
 ("Inkjet, laser or anything else", "Driver", "Prints through Chrome's print dialog"),
]
table = '<table>\n<tr><th>Printer (as named in the setup wizard)</th><th>How Live Labels prints to it first</th><th>Notes</th></tr>\n' + \
  ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>\n' for a, b, c in rows) + '</table>\n'
body = '''
<h2>What to look for in a printer for live-sale labels</h2>
<ul>
<li><strong>Not a phone-only printer.</strong> Mini label makers that only print from a phone app (for example Phomemo D30 or NIIMBOT) can\u2019t be used from a computer, so they won\u2019t work with any Chrome extension.</li>
<li><strong>Thermal, not inkjet.</strong> Thermal label printers need no ink and print one label at a time from a roll, which suits a label per sale. An inkjet or laser printer also works through Chrome's print dialog.</li>
<li><strong>A label size you can stick on small items.</strong> Common sale-label sizes are 2″ × 1″ and 2.25″ × 1.25″. Live Labels prints any size from 2″ × 1″ up to 4″ × 6″, or a custom size.</li>
<li><strong>How it connects.</strong> USB and Bluetooth printers can print straight from Chrome with no extra software. Any printer installed on your computer works through Chrome's print dialog.</li>
<li><strong>One printer or two.</strong> Shipping labels from Whatnot, TikTok Shop, eBay and Poshmark are 4″ × 6″. Some sellers keep a small printer for sale labels beside a 4″ shipping printer; others swap rolls on one 4″ printer. Check your printer's manual for the narrowest roll it takes.</li>
</ul>

<h2>Printers with built-in settings in Live Labels</h2>
<p>The setup wizard picks these settings from the printer's name, then prints test labels so you can confirm. If a printer prints lines of code instead of a label, the wizard switches to the next printer language and tries again.</p>
''' + table + '''
<p class="small">Printer languages: TSPL, EPL, ZPL and ESC/POS are commands the printer understands directly, so the label prints at exactly the size you set. “Printer's driver” means the label is sent as an image through the printer's own driver.</p>

<h2>Ways to connect</h2>
<table>
<tr><th>Connection</th><th>Extra software</th><th>Print window per label</th></tr>
<tr><td>USB, direct from Chrome (recommended)</td><td>None</td><td>No</td></tr>
<tr><td>Bluetooth, direct from Chrome</td><td>None; keep the side panel open, it holds the connection</td><td>No</td></tr>
<tr><td>Chrome's print dialog (any installed printer)</td><td>The printer's driver</td><td>Yes, unless Chrome is started with <code>--kiosk-printing</code></td></tr>
<tr><td>QZ Tray</td><td>QZ Tray, a free helper program</td><td>No</td></tr>
<tr><td>PrintNode</td><td>PrintNode, a paid service</td><td>No</td></tr>
</table>
<p><strong>On Windows:</strong> when the printer's own driver is installed, it can hold the USB connection, and Live Labels then says Chrome can't use the printer directly. Use Chrome's print dialog or QZ Tray for that printer instead.</p>

<h2>Set up your printer in about two minutes</h2>
<ol>
<li>Open the Live Labels side panel and start the printer setup wizard.</li>
<li>Choose how the printer is connected: USB cable, Bluetooth, or Chrome's print dialog.</li>
<li>Pick your printer and label size.</li>
<li>Print the test labels and click the one that reads the right way up. If neither does, tell the wizard what went wrong (sideways, blank label, cut off, or code instead of a label) and it adjusts.</li>
</ol>
<p>Test prints are always free. If something goes wrong later, see <a href="troubleshooting.html">Live Labels troubleshooting</a>.</p>
'''
faq = [
 ("Can I use my 4x6 shipping label printer for sale labels?", "Yes. Live Labels prints any size from 2″ × 1″ up to 4″ × 6″ to USB and Bluetooth thermal printers and to any printer installed on your computer. Load a roll in the size you want and pick that size in the setup wizard."),
 ("Do I need to install QZ Tray or any other software?", "No. USB and Bluetooth label printers print straight from Chrome with no extra software. QZ Tray and PrintNode are optional ways to print without a dialog to printers Chrome can't reach directly."),
 ("My printer isn't on the list. Will it work?", "Probably. Choose “Other thermal label printer” in the wizard: it starts with TSPL and tries EPL, ZPL, ESC/POS and the printer's driver until a test label prints. Any printer installed on your computer also works through Chrome's print dialog."),
 ("Why does my printer print lines of code?", "It expects a different printer language. In the setup wizard choose “It printed lines of code or text, or nothing at all” and it switches to the next language."),
 ("Which label size is best for live-sale labels?", "Most sellers use small labels such as 2″ × 1″ or 2.25″ × 1.25″, which fit on card sleeves and small bags. Use 4″ × 6″ stock if that is the only roll your printer has."),
 ("Is Live Labels affiliated with these printer brands?", "No. Printer brand names belong to their owners and are used only to describe compatibility. Live Labels is also not affiliated with Whatnot, TikTok, eBay or Poshmark."),
]
fig = '<img class="wide" src="img/store-printers.webp" alt="Live Labels printer setup wizard next to the label printer brands with built-in settings" width="1280" height="800" fetchpriority="high">\n'
page = build(slug, "Label Printers for Live Selling: What Works | Live Labels",
  "Label printers for live selling: which ones work and how to connect them",
  "Which thermal label printers work for Whatnot, TikTok Shop, eBay Live and Poshmark sale labels: built-in settings, label sizes, USB vs Bluetooth, and setup.",
  "Label printers for live selling: which ones work | Live Labels",
  answer, body, faq, "2026-12-07", "December 7, 2026", "Label printers", figure=fig,
  howto=("Set up a label printer for live-sale labels", [
    ("Start the setup wizard", "Open the Live Labels side panel and start the printer setup wizard."),
    ("Choose the connection", "Choose USB cable, Bluetooth, or Chrome's print dialog."),
    ("Pick printer and size", "Pick your printer and label size."),
    ("Print test labels", "Print the test labels and click the one that reads the right way up; if neither does, say what went wrong and the wizard adjusts.")]))
write(slug, page)
