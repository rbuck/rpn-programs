"""Render static directory indexes from RPS publication metadata."""

import argparse
import tomllib
from html import escape
from pathlib import Path
from urllib.parse import quote


def link(path, label):
    return f'<a href="{escape(quote(path, safe="/"), quote=True)}">{escape(label)}</a>'


def page(path, title, body):
    path.write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<style>
body {{ font: 16px/1.5 system-ui, sans-serif; margin: 2rem auto; padding: 0 1rem; max-width: 76rem; }}
a {{ color: #17658a; }} table {{ border-collapse: collapse; width: 100%; }}
th, td {{ text-align: left; vertical-align: top; padding: .65rem; border-bottom: 1px solid #ccc; }}
.scroll {{ overflow-x: auto; }} code {{ overflow-wrap: anywhere; }}
</style></head><body><h1>{escape(title)}</h1>{body}</body></html>
''', encoding='utf-8')


def directory(entries):
    return '<ul>' + ''.join(f'<li>{link(path, label)}</li>' for path, label in entries) + '</ul>'


def package_table(packages, prefix):
    rows = []
    for pkg in packages:
        deps = ', '.join(f'{name} {version}' for name, version in sorted(pkg.get('dependencies', {}).items()))
        cells = [escape(pkg['name']), escape(pkg['version']), escape(pkg['description']),
                 escape(', '.join(pkg.get('categories', []))), escape(', '.join(pkg.get('keywords', []))),
                 escape(pkg['license']), escape(deps or '—'),
                 link(prefix + pkg['filename'], 'Download')]
        rows.append('<tr>' + ''.join(f'<td>{cell}</td>' for cell in cells) + '</tr>')
    headers = ('Package', 'Version', 'Description', 'Categories', 'Keywords', 'License', 'Dependencies', 'Archive')
    return '<div class="scroll"><table><thead><tr>' + ''.join(f'<th scope="col">{h}</th>' for h in headers) + '</tr></thead><tbody>' + ''.join(rows) + '</tbody></table></div>'


def render(root):
    indexes = sorted(root.glob('dists/*/Packages.toml'))
    if not indexes:
        raise ValueError('No published repository indexes found')
    distributions = []
    archives = set()
    for index in indexes:
        with index.open('rb') as stream:
            packages = tomllib.load(stream)['packages']
        for pkg in packages:
            filename = pkg['filename']
            relative = Path(filename)
            if relative.parts[:1] != ('pool',) or len(relative.parts) != 2 or not (root / relative).is_file():
                raise ValueError(f'Invalid or missing published archive: {filename}')
            archives.add(filename)
        distributions.append((index, packages))
    sections = []
    for index, packages in distributions:
        name = index.parent.name
        page(index.parent / 'index.html', f'Distribution: {name}',
             directory([('../', 'Parent directory'), ('Packages.toml', 'Packages.toml')]) + package_table(packages, '../../'))
        sections.append(f'<h2>{escape(name)}</h2>' + package_table(packages, ''))
    page(root / 'dists/index.html', 'Distributions', directory([('../', 'Parent directory')] + [(index.parent.name + '/', index.parent.name + '/') for index, _ in distributions]))
    page(root / 'pool/index.html', 'Package archives', directory([('../', 'Parent directory')] + [(Path(name).name, Path(name).name) for name in sorted(archives)]))
    page(root / 'index.html', 'RPN programs', '<p>RPN Package System repository for HP-15C-compatible calculators.</p>' + directory([('dists/', 'dists/'), ('pool/', 'pool/')]) + ''.join(sections))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('publication', type=Path)
    render(parser.parse_args().publication)
