import sys; sys.path.insert(0, 'tools')
from guide_page import build, write

slug = 'organize-whatnot-orders-after-live-show.html'
W1 = 'https://help.whatnot.com/hc/en-us/articles/4406544597773-Pack-and-ship-your-order'
W2 = 'https://help.whatnot.com/hc/en-us/articles/39141311489421-Generate-and-print-shipping-labels'
W3 = 'https://help.whatnot.com/hc/en-us/articles/36466032298381'
W4 = 'https://help.whatnot.com/hc/articles/16285911553677'
W5 = 'https://help.whatnot.com/hc/en-us/articles/36860251881869-Set-up-shipping-before-your-first-show'
answer = ("To organize Whatnot orders after a live show, sort by buyer, not by item. Give each buyer one numbered box, label "
          "every item as it sells, and wait until the show ends to generate shipping labels. Then check each box against its "
          "shipment in Seller Hub, pack it, and attach the matching label.")
body = f'''
<h2>Before the show: number the boxes</h2>
<ul>
<li><strong>Set out numbered boxes, bins or bags.</strong> You need one per buyer, not one per item. Keep a few spare ones within reach.</li>
<li><strong>Check your shipping setup.</strong> Whatnot recommends reviewing it before you go live, including each product's packed weight and size with the packaging counted (<a href="{W5}">Whatnot help</a>).</li>
<li><strong>Start from box 1.</strong> In Live Labels, press <strong>New show</strong> in the side panel: lot numbers start at #1 and box numbers start over. Box numbers also start over on their own after six hours without a sale.</li>
</ul>

<h2>During the show: one label per sale</h2>
<p>Most of the sorting is won or lost here. An item that goes on a pile without a name has to be matched to a buyer later.</p>
<ol>
<li><strong>Label the item when it sells.</strong> By hand, write the buyer's username and box number. With Live Labels and auto-print on, the label prints by itself with the lot number, buyer, item, price, box number and your logo.</li>
<li><strong>Put it in the buyer's box right away.</strong> A buyer's first item gets the next free box number, and everything else they win in that show gets the same number. Their later labels also say which item it is, such as <em>BOX 7 · 2nd item</em>.</li>
<li><strong>Label the odd ones too.</strong> For a sale that didn't print, open <strong>Print a label by hand</strong> in the side panel and type the buyer's name. If a label is lost or damaged, press <strong>Reprint</strong> next to that sale.</li>
</ol>
<p>Hold off on shipping labels while you're live. Whatnot's Smart Bundling groups a buyer's eligible purchases into one shipment, and generating a label closes that bundle. Anything they buy afterwards starts a new shipment with its own shipping charge (<a href="{W4}">Whatnot help</a>).</p>

<h2>After the show: pack by box and add the shipping label</h2>
<ol>
<li><strong>Review the shipments.</strong> Open Shipments in Seller Hub and filter by <em>Needs Label</em> or by the show. Check that items are grouped correctly and that weight and dimensions match the final package (<a href="{W1}">Whatnot help</a>).</li>
<li><strong>Fix bundles first.</strong> You can bundle purchases from the same buyer before you generate labels (<a href="{W3}">Whatnot help</a>).</li>
<li><strong>Generate and print the labels.</strong> On whatnot.com you can select many shipments, generate the labels, then export shipping labels, packing slips or both, in 4 × 6 or 8.5 × 11 inches (<a href="{W2}">Whatnot help</a>).</li>
<li><strong>Pack one box at a time.</strong> Find the buyer's box, check the items against the shipment or packing slip, and pack them. Whatnot suggests leaving the package open until you've confirmed the correct label.</li>
<li><strong>Attach the label</strong> flat, with the barcode fully visible, and clear that box before you start the next one.</li>
<li><strong>Drop off in time.</strong> Whatnot asks sellers to ship within 2 business days of the sale, not counting weekends and holidays. An order counts as shipped when it gets a drop-off scan, not when you create the label (<a href="{W1}">Whatnot help</a>).</li>
</ol>

<h2>If the show is over and nothing is labeled</h2>
<p>You can still sort by buyer; it just takes longer. Export the packing slips from the Shipments page and lay out one slip per shipment. Then go through the pile item by item and put each one on the slip that lists it. Start with items only one person could have bought, and leave look-alikes, such as several copies of the same card, for last. Don't seal anything until every item on the slip is there.</p>

<h2>Common mix-ups and how to avoid them</h2>
<table>
<tr><th>What goes wrong</th><th>What prevents it</th></tr>
<tr><td>Two buyers with similar usernames</td><td>Sort by box number and use the username as a second check</td></tr>
<tr><td>A box looks complete, but one item is missing</td><td>Compare the box with the shipment or packing slip before sealing</td></tr>
<tr><td>A buyer has two shipments</td><td>Generate labels after the show, and review bundles first. If a purchase is still split, each shipment needs its own label</td></tr>
<tr><td>Boxes from two shows get mixed</td><td>Pack one show before the next, or keep them on separate shelves, because box numbers start again at 1</td></tr>
</table>
<p>Live Labels handles the sorting label on each item. It doesn't create Whatnot shipping labels or postage, and it doesn't check your boxes against Seller Hub; that check is yours. For more on the two kinds of label, see <a href="whatnot-sorting-labels-vs-shipping-labels.html">sorting labels vs shipping labels</a>. For the box system on its own, on any platform, see <a href="pack-live-show-by-box-number.html">how to pack a live show by box number</a>.</p>
'''
faq = [
 ("Should I sort Whatnot orders by buyer or by item?", "By buyer. Purchases from the same buyer may ship together, so one box per buyer matches how you pack. Sorting by item means looking for each buyer's things again at the packing table."),
 ("When should I generate Whatnot shipping labels?", "After the show ends. Whatnot says generating a label closes that buyer's bundle, and later purchases start a new shipment with a separate shipping charge."),
 ("How long do I have to ship Whatnot orders?", "Whatnot's help center says to ship each order within 2 business days of the sale, excluding weekends and holidays. Check the help page for your category and country, since rules can change."),
 ("Do I need packing slips?", "Whatnot says they're optional, but they help you keep track of what goes in each package. They're most useful when a buyer won several items."),
 ("What if a buyer wins again later in the show?", "With Live Labels, the new label shows the box number that buyer already has, so the item goes in the same box. If you label by hand, keep a list of usernames and box numbers."),
 ("Is Live Labels made by Whatnot?", "No. Live Labels is an independent Chrome extension and is not affiliated with Whatnot, TikTok, eBay or Poshmark."),
]
src = ('<h2>Sources</h2><ul class="small">'
       f'<li><a href="{W1}">Whatnot help: Pack and ship your order</a></li>'
       f'<li><a href="{W2}">Whatnot help: Generate and print shipping labels</a></li>'
       f'<li><a href="{W3}">Whatnot help: Bundle or unbundle shipments</a></li>'
       f'<li><a href="{W4}">Whatnot help: Smart Bundling</a></li>'
       f'<li><a href="{W5}">Whatnot help: Set up shipping before your first show</a></li></ul>\n'
       '<p class="small">Whatnot pages read December 16, 2026.</p>\n')
fig = '<img class="wide" src="img/store-boxes.webp" alt="Three sorting labels for the same buyer, all printed with Box 1, marked as their first, second and third item" width="1280" height="800" fetchpriority="high">\n'
page = build(slug, "How to Organize Whatnot Orders After a Live Show",
  "How to organize Whatnot orders after a live show",
  "Organize Whatnot orders after a show: number a box per buyer, label each item as it sells, then pack by box and add the shipping label. Steps and fixes.",
  "How to organize Whatnot orders after a live show | Live Labels",
  answer, body + src, faq, "2026-12-16", "December 16, 2026", "Organize Whatnot orders", figure=fig,
  howto=("Organize Whatnot orders after a live show", [
    ("Number the boxes", "Before the show, set out numbered boxes, bins or bags, one per buyer."),
    ("Label each item as it sells", "Put the buyer's username and box number on every item, by hand or with an automatic sorting label."),
    ("Drop it in the buyer's box", "Every item the same buyer wins goes in the same numbered box."),
    ("Review shipments after the show", "In Whatnot's Seller Hub, check that each buyer's items are bundled correctly and that weight and dimensions match."),
    ("Generate the shipping labels", "Once the show has ended, generate and print the shipping labels, with packing slips if you want them."),
    ("Pack by box", "Check each box against its shipment, pack it, attach the matching shipping label and drop it off."),
  ]))
write(slug, page)
