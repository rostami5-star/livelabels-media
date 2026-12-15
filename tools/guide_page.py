"""Build an English guide page in the site's house style (same head, CSS, header, hero, footer as the
other guides, redesigned Dec 15, 2026). The shared parts are copied from TEMPLATE, an existing guide,
so a later redesign of the guides carries over to new pages. Used by the tools/new_*.py scripts."""
import json, re, html
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / 'docs'
SITE = 'https://livelabels.app/'
STORE = 'https://chromewebstore.google.com/detail/cecmkcfgmebadhpbkjlhcmnnokbjkfke'
TEMPLATE = 'best-label-printers-for-whatnot.html'
# Trial wording: keep in step with the store listing and lib/license-config.js (1.32.0).
CTA_BUTTON = 'Add Live Labels to Chrome – free for 14 days or 3 shows'
CTA_NOTE = 'Up to 30 days. Start with your email, no card needed. Then $10/month or $99/year, unlimited labels.'


def _parts():
    s = (DOCS / TEMPLATE).read_text(encoding='utf-8')
    def grab(pat, what):
        m = re.search(pat, s, re.S)
        if not m:
            raise SystemExit(f'guide_page: could not find the {what} in {TEMPLATE}; the design changed, update guide_page.py')
        return m.group(0)
    return {
        'head_assets': grab(r'<link rel="preload".*?</style>', 'fonts and CSS'),
        'header': grab(r'<body>.*?<main id="main">', 'site header'),
        'media': grab(r'<div class="hero-media">.*?<p class="stage-note">.*?</p>\s*</div>', 'hero picture'),
        'footer': grab(r'</main>\s*<footer.*', 'footer'),
    }


def _campaign(text, slug):
    return re.sub(r'utm_campaign=[A-Za-z0-9_-]+', 'utm_campaign=' + slug.removesuffix('.html'), text)


def _tables(body):
    """Wrap bare tables the way the redesigned guides do (scroll box, labelled by the section heading)."""
    out, last_h2 = [], 'Table'
    for part in re.split(r'(<h2>.*?</h2>|<table>.*?</table>)', body, flags=re.S):
        if part.startswith('<h2>'):
            last_h2 = re.sub('<[^>]+>', '', part)
        elif part.startswith('<table>'):
            label = html.escape(last_h2, quote=True)
            part = f'<div class="table-box fit" tabindex="0" role="region" aria-label="{label}">{part}</div>'
        out.append(part)
    return ''.join(out)


def build(slug, title, h1, description, og_title, answer, body_html, faq, date_iso, date_text,
          crumb, figure='', howto=None, extra_graph=()):
    p = _parts()
    url = SITE + slug
    store = f'{STORE}?utm_source=website&amp;utm_medium=guide&amp;utm_campaign={slug.removesuffix(".html")}'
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
    figure = figure.replace(' fetchpriority="high"', ' loading="lazy"')
    faq_html = ''.join(f'<details><summary><h3>{html.escape(q, quote=False)}</h3></summary><p>{a}</p></details>\n'
                       for q, a in faq)
    footer = _campaign(p['footer'], slug)
    footer = re.sub(r'Last updated [A-Z][a-z]+ \d{1,2}, \d{4}\.', f'Last updated {date_text}.', footer, count=1)
    return f'''<!DOCTYPE html>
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
{p['head_assets']}
</head>
{_campaign(p['header'], slug)}
<section class="hero guide">
<div class="wrap hero-grid">
<div class="hero-copy">
<p class="crumb"><a href="./">← Live Labels</a></p>
<h1>{html.escape(h1, quote=False)}</h1>
<p class="small byline">By Amir Rostami, a Whatnot and eBay seller and the maker of Live Labels. Updated {date_text}.</p>
<p class="lead">{answer}</p>
<div class="cta-row"><a class="btn btn-mint" href="{store}">{CTA_BUTTON}</a></div>
<p class="small">{CTA_NOTE}</p>
</div>
{p['media']}
</div>
</section>

<section class="wrap section narrow article">
{figure}{_tables(body_html)}
</section>

<section id="faq" class="tint"><div class="wrap section narrow">
<h2>Frequently asked questions</h2>
<div class="faq">
{faq_html}</div>
</div></section>

<section id="guides" class="wrap section narrow">
<h2>More guides</h2>
<ul class="guides" style="margin-bottom:0">{{MORE}}</ul>
</section>

<section class="final-cta"><div class="wrap">
<h2>Let the labels print themselves</h2>
<p>{CTA_NOTE}</p>
<a class="btn btn-mint" href="{store}">{CTA_BUTTON}</a>
</div></section>
{footer}'''


def _current_guides(exclude):
    """The More guides list of the template page, so a new page links to the same guides as the others."""
    s = (DOCS / TEMPLATE).read_text(encoding='utf-8')
    m = re.search(r'<h2>More guides</h2>\s*<ul[^>]*>(.*?)</ul>', s, re.S)
    items = re.findall(r'<li><a href="([^"]+)">(.*?)</a></li>', m.group(1)) if m else []
    items = [(h, html.unescape(t)) for h, t in items if h != exclude]
    if TEMPLATE != exclude:
        items.insert(0, (TEMPLATE, 'Best label printers for Whatnot sellers (2026)'))
    return items


def write(slug, page, more=None):
    more = more if more is not None else _current_guides(slug)
    items = ''.join(f'<li><a href="{h}">{html.escape(t, quote=False)}</a></li>' for h, t in more if h != slug)
    (DOCS / slug).write_text(page.replace('{MORE}', items), encoding='utf-8')
