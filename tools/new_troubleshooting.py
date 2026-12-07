import sys; sys.path.insert(0, 'tools')
from guide_page import build, write

slug = 'troubleshooting.html'
answer = ("A sale that doesn't print is usually one of four things: auto-print is off, the show tab needs one reload, "
          "the show is open in a different Chrome window, or the sale message wasn't recognized (it is then listed under "
          "\u201cNot printed?\u201d with a Print button). Fixes for each, and for printer problems, are below.")
body = '''
<h2>Quick check before every show</h2>
<ol>
<li>The header of the side panel says <strong>Auto-print ON</strong>. If it says OFF, switch it on or press <strong>Alt+Shift+L</strong>.</li>
<li>Your show page is open in the <strong>same Chrome window</strong> as the Live Labels side panel. In Simple view the Ready card shows a tick next to “Printer connected” and “… show open”.</li>
<li>Before your first show, run the <strong>2-minute test</strong>: open any live show on your site (someone else's is fine), press <strong>Start test</strong> and watch sales come in. Nothing prints during the test.</li>
</ol>

<h2>No label printed when an item sold</h2>
<h3>Side panel header says <strong>Auto-print OFF</strong></h3>
<p><strong>Why:</strong> Auto-print is off, so sales are listed but not printed. It can also switch itself off 2 minutes after the last show tab closes, if you turned that option on.</p>
<p><strong>Fix:</strong> Switch Auto-print on, or press Alt+Shift+L. Then print any missed sale from Recent sales with <strong>Reprint</strong>.</p>
<h3>“Reload your … tab so it can be watched”</h3>
<p><strong>Why:</strong> The show page was open before Live Labels was installed or updated, so it can't be read yet.</p>
<p><strong>Fix:</strong> Press <strong>Reload tab</strong> (or Ctrl+R / ⌘R on the show page) once.</p>
<h3>“… is switched off. Press Turn on and allow access”</h3>
<p><strong>Why:</strong> eBay Live, Poshmark and other sites need your OK in Chrome before Live Labels can read them.</p>
<p><strong>Fix:</strong> Press <strong>Turn on</strong> and choose <strong>Allow</strong>. The tab reloads by itself.</p>
<h3>“Open your … live show in this window”</h3>
<p><strong>Why:</strong> The show is open in another Chrome window, or not open at all.</p>
<p><strong>Fix:</strong> Open the show in the window where the side panel is open. Streaming from your phone is fine; the computer only needs the show page open.</p>
<h3>A line under <strong>“Not printed? Messages that looked like a sale”</strong></h3>
<p><strong>Why:</strong> A message looked like a sale but didn't match a sale rule, so Live Labels didn't print it blind.</p>
<p><strong>Fix:</strong> Press <strong>Print</strong> on that line, or use <strong>Print a label by hand</strong>. Please send the message to support so it can be recognized next time.</p>
<h3>“This show page is in …” (language warning)</h3>
<p><strong>Why:</strong> Live Labels reads sale messages in English, Spanish, German, French, Italian, Portuguese and Dutch. Other languages may not print.</p>
<p><strong>Fix:</strong> Switch the show page to one of those languages, then run the 2-minute test.</p>
<h3>“Not printed: it would have come out more than 2 minutes after the sale”</h3>
<p><strong>Why:</strong> The label was held up (for example the printer was off), and a label that late would land on the wrong item.</p>
<p><strong>Fix:</strong> Press <strong>Reprint</strong> on that sale if you still need it.</p>
<h3>“Your free trial has ended”</h3>
<p><strong>Why:</strong> After the trial, labels stop printing until you subscribe. Sales are still recorded.</p>
<p><strong>Fix:</strong> Subscribe from <strong>Your plan</strong> in the side panel, then reprint what you need.</p>
<p><strong>Not read yet:</strong> on eBay Live, Buy It Now sales are not read (auctions are). On Poshmark, Buy Now sales and giveaways are not read (auctions are). Print those with <strong>Print a label by hand</strong>.</p>

<h2>A sale shows twice, or a repeat win isn't printed</h2>
<p>On TikTok Shop, when the same buyer seems to win again at the same price, Live Labels can't tell a second win from the same message shown again. It lists that line under “Not printed?” marked ↻ with a <strong>Print</strong> button instead of printing it. Press Print if it really was a second win.</p>

<h2>Labels come out sideways or upside down</h2>
<p>Open the <strong>Label &amp; logo</strong> tab and press <strong>Find orientation</strong>. It prints labels numbered 1 to 4, each turned a different way. Click the number that reads the right way up, and every label prints that way from then on.</p>

<h2>Cut off, tiny, or spread over two labels</h2>
<ul>
<li><strong>Printing straight to the printer (USB or Bluetooth):</strong> check the label size. Width is across the printer, height is along the strip. Measure one label without the gap between labels.</li>
<li><strong>Printing through Chrome's print dialog:</strong> under Destination pick your label printer, then under More settings set Paper size to your label size, Margins to None and Scale to Default, and untick Headers and footers. If your size isn't listed, add it in the printer's Printing preferences in Windows.</li>
</ul>

<h2>An extra blank label comes out</h2>
<p>Run the printer setup wizard again and choose “An extra blank label comes out”. The wizard tries the printer's tear-off settings one at a time. If that doesn't fix it, calibrate the printer for the roll: with labels loaded, hold or double-press its feed button (see its manual) until it feeds a few labels and stops, then print the test labels again.</p>

<h2>It printed lines of code, or nothing at all</h2>
<p>The printer expects a different printer language. In the setup wizard choose “It printed lines of code or text, or nothing at all”: it switches to the next printer language and prints the test again. When every language has been tried, choose “Chrome's print dialog” instead, which prints through the printer's own driver.</p>

<h2>Bluetooth printer won't connect</h2>
<ul>
<li>Keep the Live Labels side panel open during the show: it holds the Bluetooth connection to your printer. If the connection drops, press <strong>Reconnect printer</strong>.</li>
<li>If the printer is paired in your computer's Bluetooth settings rather than in Chrome, choose “Bluetooth printer paired in your computer's Bluetooth settings? Choose it here” in the setup wizard.</li>
<li>“The printer did not respond within a minute” means it is off, asleep or out of range. Turn it on and reprint.</li>
</ul>

<h2>A print window pops up for every label</h2>
<p>That happens when labels go through Chrome's print dialog. To print with no window and no click:</p>
<ul>
<li>Connect the label printer <strong>by USB or Bluetooth</strong> in the setup wizard (Direct printing, recommended).</li>
<li>Or install <strong>QZ Tray</strong>, a free helper program, and choose it in the wizard. Choose “Allow” the first time it asks.</li>
<li>Or start Chrome with <code>--kiosk-printing</code>: Chrome then prints to the last printer you picked without showing the dialog.</li>
</ul>

<h2>License key messages</h2>
<ul>
<li>“That license key wasn't found”: copy it again from your Polar account. The key is in your Polar account, not in the receipt email; the “get my license key” link under Your plan opens it.</li>
<li>“Couldn't reach the license server”: check your internet connection and try again.</li>
<li>“That license key is for a different product”: the key belongs to another product; use the Live Labels key from your Polar account.</li>
</ul>

<h2>Still stuck?</h2>
<p>Email <a href="mailto:info@element7947.com">info@element7947.com</a>. Include which site you sell on, your printer, and any line under “Not printed?” (copy the text). Amir, who makes Live Labels and sells on Whatnot and eBay himself, answers support emails.</p>
'''
faq = [
 ("Why did Live Labels stop printing in the middle of my show?", "Check the side panel header first: if it says Auto-print OFF, switch it on (Alt+Shift+L). Then look under “Not printed?” for sales that weren't recognized, and press Print on each. If the free trial has ended, labels stop until you subscribe, but sales are still recorded."),
 ("How do I reprint a label?", "Every sale is listed under Recent sales in the side panel with a Reprint button. Alt+Shift+R reprints the last label."),
 ("Can I print a label for a sale Live Labels missed?", "Yes. Press Print on the line under “Not printed?”, or use Print a label by hand and type the buyer, item and price."),
 ("Does Live Labels work if I stream from my phone?", "Yes. Stream from your phone and keep the show page open in Chrome on a computer, in the same window as the Live Labels side panel."),
 ("Why are my labels sideways?", "Press Find orientation on the Label & logo tab. It prints labels 1 to 4 turned different ways; click the one that reads right."),
 ("Is Live Labels made by Whatnot, TikTok, eBay or Poshmark?", "No. Live Labels is an independent tool and is not affiliated with, endorsed by or sponsored by Whatnot, TikTok, eBay or Poshmark."),
]
fig = '<img class="wide" src="img/store-ready.webp" alt="Live Labels side panel in Simple view: Ready – every sale prints, with the printer connected, the live show open and the test passed" width="1280" height="800" fetchpriority="high">\n'
page = build(slug, "Labels Not Printing? Live Labels Troubleshooting",
  "Live Labels troubleshooting: labels not printing and other fixes",
  "Labels not printing in your Whatnot, TikTok Shop, eBay Live or Poshmark show? Fixes for missed sales, sideways labels, blank labels and Bluetooth printers.",
  "Live Labels troubleshooting: labels not printing and other fixes | Live Labels",
  answer, body, faq, "2026-12-07", "December 7, 2026", "Troubleshooting", figure=fig)
write(slug, page)
print(len(page))
