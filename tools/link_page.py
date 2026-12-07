"""Add a new English page to the homepage Guides list, every English guide's "More guides" list,
sitemap.xml, sitemap.txt and llms.txt; then rebuild llms-full.txt.
Usage: python3 tools/link_page.py <slug.html> "<link text>" "<llms note>" """
import sys, re, glob, subprocess, datetime
from pathlib import Path
slug, text, note = sys.argv[1:4]
D = Path('docs'); url = 'https://livelabels.app/' + slug
li = f'<li><a href="{slug}">{text}</a></li>'
# homepage: first item of the Guides list
p = D / 'index.html'; s = p.read_text(encoding='utf-8')
if slug not in s:
    s = s.replace('<h2>Guides</h2>\n<ul>', '<h2>Guides</h2>\n<ul>' + li, 1); p.write_text(s, encoding='utf-8')
# guides: append before the home link in "More guides"
for f in glob.glob('docs/*.html'):
    if f.endswith(('index.html', 'privacy.html', 'terms.html', 'refund.html', slug)): continue
    s = Path(f).read_text(encoding='utf-8')
    if f'href="{slug}"' in s or '<h2>More guides</h2><ul>' not in s: continue
    s = s.replace('<h2>More guides</h2><ul>', '<h2>More guides</h2><ul>' + li, 1)
    Path(f).write_text(s, encoding='utf-8')
today = datetime.date.today().isoformat()
p = D / 'sitemap.xml'; s = p.read_text()
if url not in s:
    s = s.replace('</urlset>', f'  <url><loc>{url}</loc><lastmod>{today}</lastmod></url>\n</urlset>'); p.write_text(s)
p = D / 'sitemap.txt'; s = p.read_text()
if url not in s: p.write_text(s.rstrip('\n') + '\n' + url + '\n')
p = D / 'llms.txt'; s = p.read_text(encoding='utf-8')
if url not in s:
    s = re.sub(r'(## Guides\n\n)', r'\1' + f'- [{text}]({url}): {note}\n', s, count=1); p.write_text(s, encoding='utf-8')
subprocess.run([sys.executable, 'tools/build-llms-full.py'], check=True)
