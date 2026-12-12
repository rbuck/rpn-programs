"""Render the searchable, static repository homepage."""

from html import escape
from urllib.parse import quote

CATEGORIES = ('engineering', 'finance', 'games', 'mathematics', 'navigation',
              'photography', 'science', 'statistics', 'surveying', 'utilities')


def homepage(distributions):
    from details import package_path
    names = [index.parent.name for index, _ in distributions]
    default = 'stable' if 'stable' in names else names[0]
    options = ''.join(f'<option value="{escape(name)}"'
                      f'{" selected" if name == default else ""}>{escape(name.title())}</option>'
                      for name in names)
    categories = ''.join(
        f'<label class="category"><input type="checkbox" value="{category}">'
        f'<span>{category.title()}<small data-count="{category}"></small></span></label>'
        for category in CATEGORIES)
    entries = []
    for index, packages in distributions:
        for pkg in sorted(packages, key=lambda p: (p['name'], p['version'])):
            cats = pkg.get('categories', [])
            keywords = pkg.get('keywords', [])
            search = ' '.join([pkg['name'], pkg['description'], *keywords])
            entries.append(f'''<article data-distribution="{escape(index.parent.name)}" data-categories="{escape(' '.join(cats))}" data-search="{escape(search)}">
<div class="line"><a href="{escape(quote(package_path(index.parent.name, pkg), safe='/'))}">{escape(pkg['name'])}</a><small>{escape(pkg['version'])}</small></div>
<p>{escape(pkg['description'])}</p><small>{escape(' · '.join([*cats, pkg['license']]))}</small>
<small>Keywords: {escape(', '.join(keywords))}</small></article>''')
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>RPN Package Repository</title>
<style>
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: #fafafa; color: #171717; font: 16px/1.45 system-ui, sans-serif; }}
main {{ max-width: 768px; margin: 26px auto; padding: 16px; background: white; border: 1px solid #e4e4e4; border-radius: 18px; }}
h1 {{ font-size: 24px; margin: 0 0 12px; }} h2 {{ font-size: 18px; margin: 0 0 14px; }}
p {{ margin: 0 0 12px; }} a {{ color: #397bbd; text-decoration: none; }} a:hover {{ text-decoration: underline; }}
.intro {{ font-size: 14px; color: #555; margin: 16px 0; }} .intro strong {{ color: #171717; display: block; margin-bottom: 4px; }}
.line {{ display: flex; align-items: center; gap: 8px; justify-content: space-between; }}
.distribution {{ display: flex; align-items: center; gap: 8px; font-size: 14px; }}
select, button, input[type=search] {{ font: inherit; color: inherit; background: white; border: 1px solid #d5d5d5; border-radius: 24px; padding: 8px 16px; }}
select {{ min-width: 150px; }} button {{ cursor: pointer; font-size: 14px; padding: 4px 12px; }}
input[type=search] {{ width: 100%; margin-bottom: 14px; }}
section {{ border-top: 1px solid #ddd; margin-top: 20px; padding-top: 20px; }}
fieldset {{ border: 0; margin: 0 0 12px; padding: 0; }} legend {{ font-weight: 600; margin-bottom: 12px; }}
.categories {{ display: grid; grid-template-columns: 1fr 1fr; gap: 6px 12px; }}
.category {{ display: flex; align-items: flex-start; gap: 9px; cursor: pointer; }}
.category input {{ appearance: none; width: 20px; height: 20px; flex: 0 0 20px; border: 1px solid #ccc; border-radius: 50%; margin: 2px 0 0; background: white; }}
.category input:checked {{ background: #397bbd; border-color: #397bbd; box-shadow: inset 0 0 0 4px white; }}
small {{ display: block; color: #666; font-size: 14px; }} .category small {{ font-size: 12px; }}
article {{ border-top: 1px solid #ddd; padding: 20px 0; }} article p {{ margin: 7px 0 4px; }} article small {{ margin-top: 2px; }}
#results {{ margin-top: 20px; }} footer {{ border-top: 1px solid #ddd; padding: 20px 0 6px; text-align: center; font-size: 14px; }}
[hidden] {{ display: none !important; }}
@media (max-width: 800px) {{ main {{ margin: 16px; }} }}
@media (max-width: 380px) {{ .categories {{ grid-template-columns: 1fr; }} .distribution {{ flex-wrap: wrap; }} select {{ min-width: 0; }} }}
</style></head><body><main>
<h1>RPN Package Repository</h1><p>Discover reusable RPN programs for programmable calculators.</p>
<div class="intro"><strong>Open-source software</strong>All packages published in the official RPN Package Repository are open-source software distributed under the <a href="https://opensource.org/license/mit">MIT License</a>. Their complete source code is freely available for use, modification and redistribution, subject to the terms of the license. Packages are provided without warranty.</div>
<div class="line"><label class="distribution">Distribution <select id="distribution">{options}</select></label><small id="total"></small></div>
<section id="filters"><h2>Search packages</h2><input type="search" id="query" aria-label="Search packages" placeholder="Search names, descriptions and keywords...">
<fieldset><legend>Categories</legend><div class="categories">{categories}</div></fieldset>
<div class="line"><small id="count" aria-live="polite"></small><button type="button" id="reset">Reset filters</button></div></section>
<div id="results">{''.join(entries)}<p id="empty" hidden>No matching packages.</p></div>
<noscript><p>Enable JavaScript to filter packages. All published versions are listed above.</p></noscript>
<footer><a id="browse" href="browse/{quote(default, safe='')}/categories/">Browse categories</a> · <a id="index" href="dists/{quote(default, safe='')}/Packages.toml">Repository index</a> · <a href="pool/">Package archives</a></footer>
<script>
const distribution = document.getElementById('distribution');
const query = document.getElementById('query');
const boxes = [...document.querySelectorAll('.category input')];
const entries = [...document.querySelectorAll('#results article')];
function update() {{
    const selected = boxes.filter(box => box.checked).map(box => box.value);
    const term = query.value.trim().toLowerCase();
    const current = entries.filter(entry => entry.dataset.distribution === distribution.value);
    const matches = entry => (!selected.length || selected.some(category => entry.dataset.categories.split(' ').includes(category))) && entry.dataset.search.toLowerCase().includes(term);
    for (const entry of entries) entry.hidden = entry.dataset.distribution !== distribution.value || !matches(entry);
    for (const box of boxes) {{
        const count = current.filter(entry => entry.dataset.categories.split(' ').includes(box.value)).length;
        document.querySelector(`[data-count="${{box.value}}"]`).textContent = `(${{count}})`;
    }}
    const count = current.filter(matches).length;
    document.getElementById('total').textContent = `${{current.length}} packages`;
    document.getElementById('count').textContent = `${{count}} of ${{current.length}} packages`;
    document.getElementById('empty').hidden = count !== 0;
    document.getElementById('browse').href = `browse/${{encodeURIComponent(distribution.value)}}/categories/`;
    document.getElementById('index').href = `dists/${{encodeURIComponent(distribution.value)}}/Packages.toml`;
}}
query.addEventListener('input', update);
distribution.addEventListener('change', update);
for (const box of boxes) box.addEventListener('change', update);
document.getElementById('reset').addEventListener('click', () => {{ query.value = ''; for (const box of boxes) box.checked = false; update(); }});
update();
</script></main></body></html>'''
