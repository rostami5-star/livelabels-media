import sys; sys.path.insert(0, 'tools')
from guide_page import build, write

slug = 'whatnot-sorting-labels-vs-shipping-labels.html'
W1 = 'https://help.whatnot.com/hc/en-us/articles/39141311489421-Generate-and-print-shipping-labels'
W2 = 'https://help.whatnot.com/hc/en-us/articles/4406544597773-Pack-and-ship-your-order'
answer = ("A sorting label goes on each item the moment it sells, so you know which buyer it belongs to. A shipping label "
          "goes on the package after the show and carries the postage. On Whatnot, the shipping label comes from Whatnot's "
          "Seller Hub; the sorting label comes from you, by hand or with a tool such as Live Labels.")
body = f'''
<h2>What a sorting label is</h2>
<p>A sorting label is a small sticker you put on an item, bag or card sleeve as soon as it sells, during the show. It tells you, after the show, whose item it is. It has no postage and no carrier barcode, so it never goes on the outside of a package as a shipping label.</p>
<p>Live Labels prints one automatically for every sale with the lot number, the buyer's username, the item, the price, the buyer's box number and your logo. Common sizes are 2″ × 1″ and 2.25″ × 1.25″. The box number is the useful part: every item one buyer wins gets the same box number, so their items end up together.</p>

<h2>What a Whatnot shipping label is</h2>
<p>Whatnot asks you to generate a Whatnot shipping label in Seller Hub after a sale, before you ship. Labels come as PDFs in two sizes: 8.5 × 11 inches for standard printers and 4 × 6 inches for thermal printers (<a href="{W1}">Whatnot help</a>). You can make them one at a time from the Shipments page, or in bulk with Generate Labels and Export Shipping / Label Slips.</p>
<p>Orders from the same buyer may bundle automatically, and you can bundle or unbundle items yourself. Whatnot says to attach the label flat with the barcode fully visible (<a href="{W2}">Whatnot help</a>).</p>

<h2>Side by side</h2>
<table>
<tr><th></th><th>Sorting label</th><th>Whatnot shipping label</th></tr>
<tr><td><strong>When</strong></td><td>The moment an item sells, during the show</td><td>After the sale, before you ship</td></tr>
<tr><td><strong>Goes on</strong></td><td>The item, bag or sleeve</td><td>The outside of the package</td></tr>
<tr><td><strong>Made by</strong></td><td>You, by hand or with a tool like Live Labels</td><td>Whatnot, in Seller Hub</td></tr>
<tr><td><strong>Shows</strong></td><td>Lot, buyer, item, price, box number, your logo</td><td>Address, postage and carrier barcode</td></tr>
<tr><td><strong>Size</strong></td><td>Usually 2″ × 1″ or 2.25″ × 1.25″</td><td>4 × 6 in (thermal) or 8.5 × 11 in</td></tr>
<tr><td><strong>Pays postage</strong></td><td>No</td><td>Yes</td></tr>
</table>

<h2>Where packing slips fit</h2>
<p>A packing slip is a third piece of paper. Whatnot calls it optional: it lists the items in an order and helps you check what goes in each package. You can export packing slips, shipping labels or both from the bulk export (<a href="{W2}">Whatnot help</a>). Sorting labels do the same job earlier, on the items themselves, so there's less to match up at the packing table.</p>

<h2>Using both in one show</h2>
<ol>
<li><strong>During the show:</strong> put a sorting label on each item as it sells and drop it in the buyer's numbered box or bin.</li>
<li><strong>After the show:</strong> generate the shipping labels in Whatnot's Seller Hub, in bulk if you have many orders.</li>
<li><strong>Pack by box:</strong> each box already holds one buyer's items. Check the bundle against the packing slip if you printed one.</li>
<li><strong>Label the package:</strong> attach the shipping label flat on the outside, barcode fully visible.</li>
</ol>
<p>Live Labels can also print the shipping labels for you: turn on <strong>Also auto-print downloaded shipping-label PDFs</strong> and each shipping-label PDF you download from Whatnot prints as soon as the download finishes. It prints the PDF Whatnot gives you; it doesn't create postage.</p>
'''
faq = [
 ("Do I need sorting labels if Whatnot gives me shipping labels?", "Not strictly, but they save time. Shipping labels only exist after the sale, so during a busy show a sorting label is how you keep track of which item belongs to which buyer until you pack."),
 ("Can Live Labels print my Whatnot shipping label?", "It can print the shipping-label PDF you download from Whatnot, automatically when the download finishes, if you turn that option on. It doesn't create shipping labels or postage; those come from Whatnot."),
 ("Can one printer print both?", "Yes, if it takes both roll sizes. A 4-inch thermal printer prints 4 × 6 shipping labels, and Live Labels prints sorting labels from 2″ × 1″ up to 4″ × 6″. Many sellers keep a small printer for sorting labels and a 4-inch one for shipping, so they don't swap rolls."),
 ("What size should a sorting label be?", "Small enough to stick on the smallest item you sell. 2″ × 1″ and 2.25″ × 1.25″ are common because they fit on card sleeves and small bags."),
 ("Does Whatnot combine a buyer's orders into one shipping label?", "Whatnot says orders from the same buyer may bundle automatically, and that you can bundle and unbundle items yourself in Seller Hub."),
 ("Is Live Labels made by Whatnot?", "No. Live Labels is an independent Chrome extension and is not affiliated with, endorsed by or sponsored by Whatnot, TikTok, eBay or Poshmark."),
]
src = f'<h2>Sources</h2><ul class="small"><li><a href="{W1}">Whatnot help: Generate and print shipping labels</a></li><li><a href="{W2}">Whatnot help: Pack and ship your order</a></li></ul>\n'
fig = '<img class="wide" src="img/store-hero.webp" alt="Two printed sorting labels for the same buyer, each with box number, lot number, item, price and a shop logo" width="1280" height="800" fetchpriority="high">\n'
page = build(slug, "Whatnot Sorting Labels vs Shipping Labels | Live Labels",
  "Whatnot sorting labels vs shipping labels: what each one does",
  "Sorting labels go on items as they sell; shipping labels go on the package after the show. What each one shows, who makes it, and how to use both on Whatnot.",
  "Whatnot sorting labels vs shipping labels | Live Labels",
  answer, body + src, faq, "2026-12-08", "December 8, 2026", "Sorting vs shipping labels", figure=fig)
write(slug, page, more=[('pack-live-show-by-box-number.html', 'How to pack a live show by box number'), ('whatnot-auto-print-labels.html', 'How to auto-print labels during a Whatnot live show'), ('label-printers-for-live-selling.html', 'Label printers for live selling'), ('troubleshooting.html', 'Live Labels troubleshooting'), ('./', 'Live Labels home: features, printers and pricing')])
