#!/usr/bin/env python3
"""Rebuild docs/llms-full.txt: docs/llms.txt, then the text of every English page it links to.
Run from the repo root after changing a page: python3 tools/build-llms-full.py"""
import re
from pathlib import Path
from bs4 import BeautifulSoup, NavigableString

ROOT = Path(__file__).resolve().parent.parent / 'docs'
SITE = 'https://livelabels.app/'

def text_of(el):
    return re.sub(r'\s+', ' ', el.get_text(' ', strip=True)).replace(' ,', ',').replace(' .', '.')

def convert(main):
    out = []
    for el in main.find_all(['h1', 'h2', 'h3', 'p', 'li', 'tr', 'a'], recursive=True):
        if el.find_parent(['li', 'tr', 'p', 'h1', 'h2', 'h3']) and el.name != 'tr':
            continue
        if el.name == 'a' and (el.find_parent(['p', 'li', 'td', 'th', 'h1', 'h2', 'h3']) or 'cta' not in (el.get('class') or [])):
            continue
        t = text_of(el)
        if not t:
            continue
        if el.name in ('h1', 'h2', 'h3'):
            out.append('\n' + '#' * int(el.name[1]) + ' ' + t + '\n')
        elif el.name == 'li':
            out.append('- ' + t)
        elif el.name == 'tr':
            cells = [text_of(c) for c in el.find_all(['td', 'th'])]
            out.append('| ' + ' | '.join(cells) + ' |')
        else:
            out.append(t + '\n')
    return re.sub(r'\n{3,}', '\n\n', '\n'.join(out)).strip()

def main():
    llms = (ROOT / 'llms.txt').read_text(encoding='utf-8').rstrip() + '\n'
    urls = [SITE] + re.findall(r'\((https://livelabels\.app/[a-z0-9-]+\.html)\)', llms)
    parts = [llms]
    for url in dict.fromkeys(urls):
        rel = url[len(SITE):] or 'index.html'
        soup = BeautifulSoup((ROOT / rel).read_text(encoding='utf-8'), 'html.parser')
        for tag in soup(['script', 'style', 'video', 'img', 'header', 'footer', 'nav']):
            tag.decompose()
        body = soup.find('main') or soup.body
        parts.append(f'---\nSource: {url}\n\n' + convert(body) + '\n')
    (ROOT / 'llms-full.txt').write_text('\n'.join(parts), encoding='utf-8')
    print('pages:', len(parts) - 1)

if __name__ == '__main__':
    main()
