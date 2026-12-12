"""Render human-facing pages from published indexes and package archives."""

import re
import shutil
import tarfile
from collections import defaultdict
from html import escape
from pathlib import Path
from urllib.parse import quote

from homepage import CATEGORIES


def package_path(distribution, pkg):
    return f'browse/{distribution}/packages/{pkg["name"]}/{pkg["version"]}/'


def link(path, label):
    return f'<a href="{escape(quote(path, safe="/"))}">{escape(label)}</a>'


def page(path, title, crumbs, body):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>{escape(title)}</title>
<style>
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: #fafafa; color: #171717; font: 16px/1.45 system-ui, sans-serif; }}
main {{ max-width: 768px; margin: 26px auto; padding: 16px; background: white; border: 1px solid #e4e4e4; border-radius: 18px; }}
h1 {{ font-size: 24px; }} h2 {{ font-size: 18px; }} h3 {{ font-size: 16px; }}
a {{ color: #397bbd; text-decoration: none; }} a:hover {{ text-decoration: underline; }}
nav, small {{ color: #666; font-size: 14px; }} article, section {{ border-top: 1px solid #ddd; padding: 16px 0; }}
pre {{ background: #fafafa; padding: 12px; overflow: auto; }} dd {{ margin: 0 0 12px; overflow-wrap: anywhere; }}
@media (max-width: 800px) {{ main {{ margin: 16px; }} }}
</style></head><body><main><nav aria-label="Breadcrumb">{crumbs}</nav><h1>{escape(title)}</h1>{body}</main></body></html>''', encoding='utf-8')


def listing(packages, prefix):
    return ''.join(f'<article>{link(prefix + p["name"] + "/" + p["version"] + "/", p["name"])} '
                   f'<small>{escape(p["version"])}</small><p>{escape(p["description"])}</p></article>'
                   for p in sorted(packages, key=lambda p: (p['name'], p['version']))) or '<p>No packages.</p>'


def markdown(source):
    """Render the small Markdown subset used by package documentation safely."""
    def inline(value):
        return re.sub(r'`([^`]+)`', r'<code>\1</code>', escape(value))
    output = []
    in_list = False
    for line in source.splitlines():
        if not line.startswith('- ') and in_list:
            output.append('</ul>')
            in_list = False
        if line.startswith('- '):
            if not in_list:
                output.append('<ul>')
                in_list = True
            output.append(f'<li>{inline(line[2:])}</li>')
        elif match := re.match(r'^(#{1,6}) (.*)$', line):
            level = min(len(match[1]) + 2, 6)
            output.append(f'<h{level}>{inline(match[2])}</h{level}>')
        elif line.strip():
            output.append(f'<p>{inline(line)}</p>')
    if in_list:
        output.append('</ul>')
    return ''.join(output)


def archive_text(root, pkg):
    result = {}
    with tarfile.open(root / pkg['filename'], 'r:gz') as archive:
        for name in ('README.md', 'program.rpn', 'manifest.toml', 'LICENSE'):
            member = archive.getmember(f'{pkg["name"]}/{name}')
            if not member.isfile() or member.size > 4 * 1024 * 1024:
                raise ValueError(f'Invalid documentation member: {pkg["filename"]}: {name}')
            with archive.extractfile(member) as stream:
                result[name] = stream.read().decode('utf-8')
    return result


def render_details(root, distributions):
    # This subtree is exclusively generated; remove obsolete pages on rerender.
    browse = root / 'browse'
    if browse.exists():
        shutil.rmtree(browse)
    page(browse / 'index.html', 'Browse distributions', link('../', 'Home'),
         ''.join(f'<article>{link(index.parent.name + "/", index.parent.name.title())}</article>'
                 for index, _ in distributions))
    for index, packages in distributions:
        dist = index.parent.name
        base = browse / dist
        home = link('../../', 'Home')
        cats = sorted(set(CATEGORIES) | {c for p in packages for c in p.get('categories', [])})
        page(base / 'index.html', dist.title(), home,
             f'<p>{link("categories/", "Browse categories")}</p>' + listing(packages, 'packages/'))
        page(base / 'categories/index.html', 'Categories', link('../../../', 'Home') + ' / ' + link('../', dist),
             ''.join(f'<article>{link(c + "/", c.title())} ({sum(c in p.get("categories", []) for p in packages)})</article>' for c in cats))
        for category in cats:
            if not re.fullmatch(r'[a-z]+(?:-[a-z]+)*', category):
                raise ValueError(f'Invalid category page name: {category}')
            page(base / 'categories' / category / 'index.html', category.title(),
                 link('../../../../', 'Home') + ' / ' + link('../../', dist) + ' / ' + link('../', 'Categories'),
                 listing([p for p in packages if category in p.get('categories', [])], '../../packages/'))
        groups = defaultdict(list)
        for pkg in packages:
            groups[pkg['name']].append(pkg)
        for name, versions in sorted(groups.items()):
            page(base / 'packages' / name / 'index.html', name,
                 link('../../../../', 'Home') + ' / ' + link('../../', dist),
                 '<h2>Published versions</h2>' + ''.join(f'<article>{link(p["version"] + "/", p["version"])}<p>{escape(p["description"])}</p></article>' for p in sorted(versions, key=lambda p: p['version'])))
            for pkg in versions:
                docs = archive_text(root, pkg)
                target = root / package_path(dist, pkg)
                categories = ', '.join(link('../../../categories/' + c + '/', c) for c in pkg.get('categories', []))
                deps = ', '.join(f'{n} {v}' for n, v in sorted(pkg.get('dependencies', {}).items()))
                fields = [('Distribution', escape(dist)), ('Categories', categories), ('Keywords', escape(', '.join(pkg.get('keywords', [])))), ('License', escape(pkg['license'])), ('Dependencies', escape(deps or 'None')), ('Size', f'{pkg["size"]:,} bytes'), ('SHA-256', escape(pkg['sha256']))]
                body = f'<p>{escape(pkg["description"])}</p><section><h2>Package information</h2><dl>' + ''.join(f'<dt>{k}</dt><dd>{v or "—"}</dd>' for k, v in fields) + '</dl></section>'
                body += '<section><h2>Documentation</h2>' + markdown(docs['README.md']) + '</section>'
                for filename in ('program.rpn', 'manifest.toml', 'LICENSE'):
                    body += f'<section><h2>{filename}</h2><pre>{escape(docs[filename])}</pre></section>'
                body += '<section>' + link('../../../../../' + pkg['filename'], Path(pkg['filename']).name) + '</section>'
                page(target / 'index.html', f'{name} {pkg["version"]}', link('../../../../../', 'Home') + ' / ' + link('../../../', dist) + ' / ' + link('../', name), body)
