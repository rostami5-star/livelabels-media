"""Add a new English page to the homepage Guides list, every English guide's "More guides" list,
sitemap.xml, sitemap.txt and llms.txt; then rebuild llms-full.txt.
Usage: python3 tools/link_page.py <slug.html> "<link text>" "<llms note>" ["<homepage guide group>"]
Matches the Dec 15, 2026 design (<ul class="guides">) and the older one, and stops with an error
instead of silently skipping when a list can't be found."""
import sys, re, glob, subprocess, datetime
from pathlib import Path
slug, text, note = sys.argv[1:4]
D = Path('docs'); url = 'https://livelabels.app/' + slug
li = f'<li><a href="{slug}">{text}</a></li>'
SKIP = ('index.html', 'privacy.html', 'terms.html', 'refund.html', 'bye.html', slug)

def add_first(s, heading):
    """Insert li as the first item of the list right after <h2>{heading}</h2>; return (new text, ok)."""
    pat = re.compile(r'(<h2>' + re.escape(heading) + r'</h2>\s*<ul[^>]*>)')
    t, n = pat.subn(lambda m: m.group(1) + li, s, count=1)
    return t, n == 1

# homepage: first item of the Guides list. Since the homepage polish (grouped guides), the Guides
# section holds several <h3>group</h3><ul class="guides"> lists: the page goes into the group named
# by the optional 4th argument, or the first group after <h2>Guides</h2>.
group = sys.argv[4] if len(sys.argv) > 4 else None
p = D / 'index.html'; s = p.read_text(encoding='utf-8')
if f'href="{slug}"' not in s:
    s, ok = add_first(s, 'Guides')
    if not ok:
        h3 = re.escape(group) if group else r'[^<]+'
        pat = re.compile(r'(<h2>Guides</h2>.*?<h3>' + h3 + r'</h3>\s*<ul class="guides">)', re.S)
        s, n = pat.subn(lambda m: m.group(1) + li, s, count=1)
        ok = n == 1
    if not ok: sys.exit(f'link_page: no Guides list{" for group " + group if group else ""} found on the homepage')
    p.write_text(s, encoding='utf-8')
print('homepage: linked')

# guides: first item of "More guides"
done, missing = 0, []
for f in sorted(glob.glob('docs/*.html')):
    if f.endswith(SKIP): continue
    s = Path(f).read_text(encoding='utf-8')
    if f'href="{slug}"' in s: done += 1; continue
    s, ok = add_first(s, 'More guides')
    if ok: Path(f).write_text(s, encoding='utf-8'); done += 1
    else: missing.append(f)
print(f'guides: linked from {done}; no More guides list: {missing or "none"}')

today = datetime.date.today().isoformat()
p = D / 'sitemap.xml'; s = p.read_text()
if url not in s:
    s = s.replace('</urlset>', f'  <url><loc>{url}</loc><lastmod>{today}</lastmod></url>\n</urlset>'); p.write_text(s)
p = D / 'sitemap.txt'; s = p.read_text()
if url not in s: p.write_text(s.rstrip('\n') + '\n' + url + '\n')
p = D / 'llms.txt'; s = p.read_text(encoding='utf-8')
if url not in s:
    s, n = re.subn(r'(## Guides\n\n)', r'\1' + f'- [{text}]({url}): {note}\n', s, count=1)
    if not n: sys.exit('link_page: no "## Guides" section in llms.txt')
    p.write_text(s, encoding='utf-8')
subprocess.run([sys.executable, 'tools/build-llms-full.py'], check=True)
