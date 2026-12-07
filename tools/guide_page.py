"""Build an English guide page in the site's house style (same head, CSS, byline and footer as the
other guides). Used by the scripts that add new guides; see build_* calls at the bottom of each."""
import json, re, html
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / 'docs'
SITE = 'https://livelabels.app/'
STORE = 'https://chromewebstore.google.com/detail/cecmkcfgmebadhpbkjlhcmnnokbjkfke'

def _css():
    s = (DOCS / 'pack-live-show-by-box-number.html').read_text(encoding='utf-8')
    return re.search(r'<style>.*?</style>', s, re.S).group(0)

def build(slug, title, h1, description, og_title, answer, body_html, faq, date_iso, date_text,
          crumb, figure='', howto=None, extra_graph=()):
    url = SITE + slug
    cta = (f'<p><a href="{STORE}?utm_source=website&amp;utm_medium=guide&amp;utm_campaign={slug.removesuffix(".html")}" '
           'style="display:inline-block;background:var(--teal);color:#fff;padding:12px 20px;border-radius:10px;text-decoration:none;font-weight:600">'
           'Add Live Labels to Chrome – free for 14 days or 3 shows</a><br><small>Then $10/month or $99/year, unlimited labels. No card needed to start.</small></p>')
    graph = [
        {"@type": "WebPage", "@id": url + "#page", "url": url, "name": og_title, "description": description,
         "dateModified": date_iso, "isPartOf": {"@id": SITE + "#website"}, "about": {"@id": SITE + "#app"},
         "author": {"@type": "Person", "@id": SITE + "#founder", "name": "Amir Rostami"},
         "publisher": {"@id": SITE + "#org"}, "image": SITE + "img/marquee.png"},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Live Labels", "item": SITE},
            {"@type": "ListItem", "position": 2, "name": crumb, "item": url}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', a)}} for q, a in faq]},
    ]
    if howto:
        graph.append({"@type": "HowTo", "name": howto[0], "step": [
            {"@type": "HowToStep", "position": i + 1, "name": n, "text": t} for i, (n, t) in enumerate(howto[1])]})
    graph += list(extra_graph)
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    esc = lambda x: html.escape(x, quote=True)
    faq_html = ''.join(f'<h3>{html.escape(q, quote=False)}</h3><p>{a}</p>' for q, a in faq)
    page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>{html.escape(title, quote=False)}</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/img/icon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="alternate" type="text/markdown" href="llms.txt" title="Live Labels for AI assistants">
<meta property="og:type" content="article"><meta property="og:title" content="{esc(og_title)}"><meta property="og:description" content="{esc(description)}"><meta property="og:image" content="{SITE}img/marquee.png"><meta property="og:url" content="{url}">
<script type="application/ld+json">{ld}</script>
{_css()}
<style>code {{ overflow-wrap: anywhere; }} @media (max-width: 480px) {{ th, td {{ padding: 10px 8px; font-size: 15px; }} }}</style>
</head><body><main style="max-width:780px;margin:0 auto;padding:24px 20px 60px">
<p><a href="./">← Live Labels</a></p>
<h1>{html.escape(h1, quote=False)}</h1>
<p class="small">By Amir Rostami, a Whatnot and eBay seller and the maker of Live Labels. Updated {date_text}.</p>
<p><strong>{answer}</strong></p>
{cta}
{figure}{body_html}
<h2>Frequently asked questions</h2>{faq_html}
<h2>More guides</h2><ul>{{MORE}}</ul>
<p style="color:var(--muted);font-size:14px;margin-top:40px">Last updated {date_text}. Live Labels is an independent Chrome extension by Element 79/47, LLC and is not affiliated with, endorsed by or sponsored by Whatnot, TikTok, eBay or Poshmark. Printer brand names belong to their owners and are used only to describe compatibility. <a href="terms.html">Terms</a> · <a href="privacy.html">Privacy</a> · <a href="refund.html">Refunds</a></p>
</main></body></html>
'''
    return page

MORE = [
    ('troubleshooting.html', 'Live Labels troubleshooting: labels not printing and other fixes'),
    ('whatnot-auto-print-labels.html', 'How to auto-print labels during a Whatnot live show'),
    ('tiktok-shop-live-labels.html', 'Auto-print sale labels for TikTok Shop LIVE'),
    ('ebay-live-auction-labels.html', 'Print a label for every eBay Live auction'),
    ('poshmark-posh-show-labels.html', 'Print labels for Poshmark Posh Show auctions'),
    ('pack-live-show-by-box-number.html', 'How to pack a live show by box number'),
    ('./', 'Live Labels home: features, printers and pricing'),
]

def write(slug, page, more=MORE):
    items = ''.join(f'<li><a href="{h}">{html.escape(t, quote=False)}</a></li>' for h, t in more if h != slug)
    (DOCS / slug).write_text(page.replace('{MORE}', items), encoding='utf-8')
