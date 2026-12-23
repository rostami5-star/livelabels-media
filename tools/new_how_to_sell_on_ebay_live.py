import sys; sys.path.insert(0, 'tools')
from guide_page import build, write

slug = 'how-to-sell-on-ebay-live.html'
E_FAQ = 'https://pages.ebay.com/ebaylive-faq'
E_ELIG = 'https://community.ebay.com/forum/ebay-live-58045/topic/how-to-become-an-ebay-live-seller-eligibility-how-to-start-493260/?focus_post=1918853'
E_FIRST = 'https://community.ebay.com/forum/ebay-live-58045/topic/get-started-with-ebay-live-reference-guides-for-your-first-show-487821/'
E_BEST = 'https://community.ebay.com/forum/ebay-live-58045/topic/live-selling-best-practices-keep-improving-your-ebay-live-shows-492033/'
E_HELP = 'https://www.ebay.co.uk/help/selling/ebay-live/livestream-selling-ebay-live?id=5762'
E_FEES = 'https://www.ebay.com/ebaylive/seller-pricing'

answer = ("To sell on eBay Live you need an eligible eBay business selling account in good standing and items in a category "
          "eBay Live supports. Check your eligibility on eBay's Live seller page: you either get access to Live Studio or join "
          "a waitlist. In Live Studio you schedule an event, add listings, and go live.")

body = f'''
<h2>How eBay Live works and how to apply</h2>
<p>eBay Live is eBay's livestream shopping. Sellers show items on camera and buyers bid or buy while they watch. According to eBay's FAQ, a show can run <strong>live auctions</strong>, with an optional extended timer, and <strong>Buy It Now</strong> listings. A bid in the last 5 seconds of an auction adds 5 seconds, and the winning bidder is charged for the item and shipping automatically (<a href="{E_FAQ}">eBay Live FAQ</a>).</p>
<p><strong>Who can sell.</strong> eBay opens eBay Live to eligible professional sellers with a business selling account in the US, UK, Canada, Germany, France and Italy, and to sellers with a Pro subscription in Australia. Registered businesses and sole proprietors both count. eBay also looks at account standing (its risk and policy requirements) and at your categories; some categories or formats need extra approval, and meeting the requirements does not guarantee access (<a href="{E_ELIG}">eBay: how to become an eBay Live seller</a>).</p>
<p><strong>How to apply.</strong></p>
<ol>
<li>Go to the eBay Live seller page.</li>
<li>Sign in with your eBay business account, or register and set up a seller account if you are new to selling.</li>
<li>Check your eligibility status. You either get access to <strong>Live Studio</strong> to start onboarding, or you go on a waitlist and eBay emails you when live selling opens to you.</li>
</ol>
<p><strong>Fees.</strong> On eBay's US fee page, eBay Live has no listing fees at the moment. The commission is 6% for most categories and 4% for coins, bullion and sneakers, capped at $100 per item, plus payment processing of 2.9% + $0.30 per order. Commission is charged on the total sale amount, including shipping and sales tax. Fees change, so check <a href="{E_FEES}">eBay's Live fee page</a> before your first show.</p>

<h2>Setting up your first show</h2>
<p>eBay's own guides for a first show follow the same order: create the event, prepare the listings, promote it, then go live (<a href="{E_FIRST}">eBay: reference guides for your first show</a>).</p>
<ol>
<li><strong>Create an event in Live Studio.</strong> Pick a date and time so buyers can find and follow the show.</li>
<li><strong>Add your listings and order the lineup.</strong> Live Studio is where you add listings and organize your lineup; you go live, show items and run auctions from <strong>Stream manager</strong> (<a href="{E_HELP}">eBay help</a>).</li>
<li><strong>Promote the show.</strong> eBay suggests giving viewers a reason to tune in each time, even if you stream regularly (<a href="{E_BEST}">eBay: live selling best practices</a>).</li>
<li><strong>Check the setup.</strong> eBay recommends clear lighting, a steady camera and audio that is easy to hear. You can also block individual buyers or set buyer requirements, such as shipping location or a history of unpaid items (<a href="{E_FAQ}">eBay Live FAQ</a>).</li>
<li><strong>Get the labels ready.</strong> Have numbered boxes or bags at hand, one per buyer. If you use Live Labels, pick eBay Live in its side panel, allow it to read ebay.com, and press <strong>Start test</strong> under “Test before your first show”: you watch any eBay Live show for about 2 minutes, see the sales it catches, and nothing prints.</li>
</ol>

<h2>Labeling and packing what sells</h2>
<p>Items sell fast in a live show, so mark each one with the buyer the moment it sells. Otherwise you are matching items to usernames after the show.</p>
<ul>
<li><strong>By hand.</strong> Write the buyer's username and a box number on a sticker and put the item in that buyer's box.</li>
<li><strong>With Live Labels.</strong> Open your own show's page on ebay.com in Chrome on your computer and keep that tab open while you sell. With auto-print on, each auction that ends prints a sorting label with the lot number, the winner, the item, the winning bid and a box number. A buyer's first item gets the next free box number and everything else they win in the show gets the same one. <strong>Buy It Now sales on eBay Live are not read yet</strong>; print those from <strong>Print a label by hand</strong> in the side panel. The full setup is in <a href="ebay-live-auction-labels.html">print a label for every eBay Live auction</a>.</li>
</ul>
<p><strong>After the show.</strong> eBay says sellers use Seller Hub and Stream manager to review sales, manage orders and buy postage labels (<a href="{E_HELP}">eBay help</a>). eBay also points sellers to <em>video receipts</em>, clips of the moment a sold item was pinned in your stream, which you find when you review a completed sale (<a href="{E_BEST}">eBay: live selling best practices</a>). Pack box by box: every item in a box belongs to one buyer, so you check it against that buyer's order and add the shipping label. <a href="pack-live-show-by-box-number.html">How to pack a live show by box number</a> walks through it.</p>
<p>A sorting label is not postage. Live Labels prints the label that tells you whose item it is; the shipping label still comes from eBay. See <a href="whatnot-sorting-labels-vs-shipping-labels.html">sorting labels vs shipping labels</a> for the difference.</p>
'''

faq = [
 ("Who can sell on eBay Live?", "Eligible professional sellers with an eBay business selling account in the US, UK, Canada, Germany, France or Italy, or a Pro subscription in Australia, whose account is in good standing and whose categories are supported. eBay may put you on a waitlist first."),
 ("How do I apply to sell on eBay Live?", "Go to the eBay Live seller page, sign in with your business account (or register one), and check your eligibility status. You either get access to Live Studio or join a waitlist and get an email when it opens to you."),
 ("How much does eBay Live charge sellers?", "On eBay's US fee page there are no listing fees at the moment; the commission is 6% for most categories and 4% for coins, bullion and sneakers, capped at $100 per item, plus 2.9% + $0.30 per order for payment processing. Check eBay's fee page, as fees change."),
 ("Can I sell Buy It Now items on eBay Live?", "Yes. eBay Live shows can run live auctions and Buy It Now listings. Live Labels prints a label for each auction that ends; it does not read Buy It Now sales on eBay Live yet, so print those by hand from its side panel."),
 ("Does Live Labels work on a phone or in the eBay app?", "No. Live Labels is a Chrome extension, so it runs in Chrome on a computer. Open your show's page on ebay.com in Chrome on that computer and keep the tab open while you sell."),
 ("Is Live Labels made by eBay?", "No. Live Labels is an independent Chrome extension by Element 79/47, LLC and is not affiliated with, endorsed by or sponsored by Whatnot, TikTok, eBay or Poshmark."),
]
howto = ("How to start selling on eBay Live", [
 ("Check eligibility", "Go to the eBay Live seller page, sign in with an eBay business account and check your eligibility status."),
 ("Create an event", "In Live Studio, create an event with a date and time."),
 ("Add listings", "Add your listings in Live Studio and order the lineup."),
 ("Promote the show", "Give viewers a reason to tune in before the show starts."),
 ("Prepare labels", "Set out one numbered box per buyer and test your label setup before the show."),
 ("Go live", "Go live from Stream manager, run your auctions and label each item as it sells."),
 ("Ship", "After the show, review orders and buy postage labels in Seller Hub, then pack box by box."),
])
src = (f'<h2>Sources</h2><p class="small">Read December 23, 2026. eBay Live rules and fees change; eBay\'s pages are the final word.</p><ul class="small">'
       f'<li><a href="{E_FAQ}">eBay Live FAQ</a></li>'
       f'<li><a href="{E_ELIG}">eBay Community (eBay staff): How to become an eBay Live seller</a></li>'
       f'<li><a href="{E_FIRST}">eBay Community (eBay staff): Reference guides for your first show</a></li>'
       f'<li><a href="{E_BEST}">eBay Community (eBay staff): Live selling best practices</a></li>'
       f'<li><a href="{E_HELP}">eBay help: Livestream selling on eBay Live</a></li>'
       f'<li><a href="{E_FEES}">eBay: Selling fees on eBay Live (US)</a></li>'
       '<li>Live Labels eBay Live setup steps (extension code, lib/onboarding.js and content/detector.js)</li></ul>\n')
fig = '<img class="wide" src="img/store-boxes.webp" alt="Three sorting labels for the same buyer, all printed with Box 1, so the whole eBay Live order is packed together" width="1280" height="800" fetchpriority="high">\n'
page = build(slug, "How to Sell on eBay Live: A Beginner's Guide | Live Labels",
  "How to sell on eBay Live: a beginner's guide",
  "Who can sell on eBay Live, how to apply, what it costs, how to set up your first show, and how to label and pack what sells.",
  "How to sell on eBay Live: a beginner's guide | Live Labels",
  answer, body + src, faq, "2026-12-23", "December 23, 2026", "How to sell on eBay Live", figure=fig, howto=howto)
write(slug, page)
