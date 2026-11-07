#!/usr/bin/env python3
"""Check generated homepage links, assets, structure, and metadata without network access."""
import json
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


class Document(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.elements = []
        self.feed(path.read_text())

    def handle_starttag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))


root = Path(sys.argv[1] if len(sys.argv) > 1 else 'public').resolve()
home_path = root / 'index.html'
home = Document(home_path)
ids = [a['id'] for _, a in home.elements if 'id' in a]
assert len(ids) == len(set(ids)), 'Duplicate homepage anchor'
assert sum('featured-card' in a.get('class', '').split() for _, a in home.elements) == 3
assert all(anchor in ids for anchor in ['featured-work', 'work', 'experience', 'focus', 'research', 'architecture', 'contact'])
assert any(t == 'link' and a.get('rel') == 'canonical' for t, a in home.elements)
assert any(t == 'meta' and a.get('property') == 'og:image' for t, a in home.elements)
assert any(t == 'meta' and a.get('name') == 'description' and a.get('content') for t, a in home.elements)
for tag, attrs in home.elements:
    if tag not in ['a', 'img']:
        continue
    url = attrs.get('href' if tag == 'a' else 'src', '')
    if tag == 'img':
        assert attrs.get('alt'), f'Missing image description: {url}'
        assert attrs.get('width') and attrs.get('height'), f'Missing image dimensions: {url}'
    parsed = urlsplit(url)
    if parsed.scheme in ['http', 'https']:
        assert parsed.hostname, f'Invalid external URL: {url}'
    if parsed.scheme == 'mailto' or parsed.netloc and parsed.netloc != 'eliseuv.dev':
        continue
    if parsed.scheme and parsed.scheme not in ['http', 'https']:
        raise AssertionError(f'Unexpected URL scheme: {url}')
    target = root / unquote(parsed.path).lstrip('/') if parsed.path else home_path
    if target.is_dir():
        target /= 'index.html'
    assert target.is_file(), f'Missing local target: {url}'
    if parsed.fragment:
        target_ids = [a.get('id') for _, a in Document(target).elements]
        assert unquote(parsed.fragment) in target_ids, f'Missing anchor: {url}'
raw = home_path.read_text()
structured = raw.split('<script type="application/ld+json">', 1)[1].split('</script>', 1)[0]
assert json.loads(structured)['@type'] == 'Person'
assert '.wasm' not in raw and 'data-animated-src' not in raw, 'Homepage eagerly loads a simulation or animation'
print('Homepage structure, metadata, image assets, and local CTA targets passed.')
