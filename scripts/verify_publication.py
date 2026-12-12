"""Check published archive integrity, local HTML links and retained versions."""

import argparse
import hashlib
import tomllib
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import unquote, urlsplit
from urllib.request import urlopen


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            self.links.extend(value for key, value in attrs if key == 'href' and value)


def verify(root, previous=None, bootstrap=False):
    indexes = sorted(root.glob('dists/*/Packages.toml'))
    if not indexes:
        raise ValueError('No publication indexes found')
    for index in indexes:
        packages = tomllib.loads(index.read_text())['packages']
        current = {(p['name'], p['version']): p for p in packages}
        for package in packages:
            archive = root / package['filename']
            if package['license'] != 'MIT':
                raise ValueError(f'{archive}: official repository requires MIT')
            data = archive.read_bytes()
            if len(data) != package['size'] or hashlib.sha256(data).hexdigest() != package['sha256']:
                raise ValueError(f'{archive}: size or SHA-256 mismatch')
        if previous:
            url = previous.rstrip('/') + '/' + index.relative_to(root).as_posix()
            try:
                with urlopen(url, timeout=30) as response:
                    old = tomllib.loads(response.read().decode('utf-8'))['packages']
            except HTTPError as error:
                if error.code != 404 or not bootstrap:
                    raise
                print(f'Bootstrap: no previous index at {url}')
                old = []
            for package in old:
                key = package['name'], package['version']
                if current.get(key) != package:
                    raise ValueError(f'{index}: previously published package changed or removed: {key}')
    for page in root.rglob('*.html'):
        parser = Links()
        parser.feed(page.read_text())
        for href in parser.links:
            url = urlsplit(href)
            if url.scheme or url.netloc or not url.path:
                continue
            target = (page.parent / unquote(url.path)).resolve()
            if not target.is_relative_to(root.resolve()):
                raise ValueError(f'{page}: link escapes publication: {href}')
            if target.is_dir():
                target /= 'index.html'
            if not target.is_file():
                raise ValueError(f'{page}: broken link: {href}')
    print('Publication verified')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path)
    parser.add_argument('--previous')
    parser.add_argument('--bootstrap', action='store_true')
    args = parser.parse_args()
    if args.previous is not None and not args.previous.startswith('https://'):
        parser.error('--previous must be an HTTPS URL')
    verify(args.root, args.previous, args.bootstrap)
