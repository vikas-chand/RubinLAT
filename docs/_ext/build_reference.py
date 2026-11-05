"""Generate reference text from real parser statements, policies and stored records.

No engine module is imported. AST extraction executes only parser construction
and pure recipe definitions, stopping before parse_args or CLI dispatch.
"""
from pathlib import Path
import argparse
import ast
import hashlib
import json
import math
import re
import shutil

W = Path(__file__).resolve().parents[2]
DOCS = W / 'docs'
GALLERY = DOCS / '_static/gallery'
PRODUCTS = ('SUMMARY', 'IMAGE', 'POSITION', 'LIGHTCURVE', 'SPECTRUM', 'FLASH', 'COINCIDENCES', 'DATA')

def put(name, text):
    path = DOCS / name
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists() or path.read_text() != text: path.write_text(text)

def source_link(path, line=None):
    suffix = f':{line}' if line else ''
    return f'[{path}{suffix}](../_static/source/{path})'

def parser_for(filename):
    tree = ast.parse((W / filename).read_text())
    blocks = [n.body for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'main']
    blocks += [n.body for n in tree.body if isinstance(n, ast.If) and '__name__' in ast.unparse(n.test)]
    for block in blocks:
        prefix = []
        for stmt in block:
            calls = [n for n in ast.walk(stmt) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
                     and n.func.attr == 'parse_args']
            if calls:
                var = calls[0].func.value.id
                # A real argparse parser, created by the original source statements.
                ns = {'argparse': argparse, '__doc__': ast.get_docstring(tree), '__name__': 'docs_parser'}
                for n in tree.body:
                    if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'BROKERS' for t in n.targets):
                        ns['BROKERS'] = [ast.literal_eval(k) for k in n.value.keys]
                exec(compile(ast.Module(body=prefix, type_ignores=[]), filename, 'exec'), ns)
                parser = ns[var]
                parser.prog = 'python -m ' + filename[:-3].replace('/', '.')
                return parser
            prefix.append(stmt)
    raise ValueError('No parser construction block: ' + filename)

def pure_policy():
    ns = {'math': math, 'json': json}
    for filename, names in [
        ('engine/profiles.py', {'PROFILE_GRB_R3', 'PROFILE_SN_R3'}),
        ('engine/r5_policy.py', {'POLICIES', 'POLICY_OPTIONS', 'DECADE_MARKS', 'CLASS_TABLE', 'recipe', 'valid_policies', 'ladder'})]:
        tree = ast.parse((W / filename).read_text())
        selected = [n for n in tree.body if
                    (isinstance(n, ast.FunctionDef) and n.name in names) or
                    (isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id in names for t in n.targets))]
        exec(compile(ast.Module(body=selected, type_ignores=[]), filename, 'exec'), ns)
    return ns

def cli():
    text = '# CLI reference\n\nGenerated on every Sphinx build from the actual argparse construction statements. '
    text += 'The extractor stops before argument parsing and command dispatch. No engine module is imported. '
    text += 'Defaults below are parser defaults; environment-dependent resolution is described in [Configuration](configuration.md).\n\n'
    for filename in ['engine/rubinlat_orcus.py', 'engine/rubinlat_search.py', 'engine/rubinlat_run.py', 'engine/fetch.py', 'engine/connector.py']:
        parser = parser_for(filename)
        text += f'## {Path(filename).stem}\n\nSource: {source_link(filename)}.\n\n'
        def emit(p, label):
            nonlocal text
            text += f'### {label}\n\n```text\n{p.format_help().rstrip()}\n```\n\n'
            text += '| Argument | Default | Required |\n|---|---|---|\n'
            for a in p._actions:
                if isinstance(a, argparse._SubParsersAction) or a.dest == 'help': continue
                text += f'| `{", ".join(a.option_strings) or a.dest}` | `{a.default!r}` | {a.required} |\n'
            text += '\n'
            for a in p._actions:
                if isinstance(a, argparse._SubParsersAction):
                    for name, child in a.choices.items():
                        child.prog = p.prog + ' ' + name
                        emit(child, label + ' ' + name)
        emit(parser, Path(filename).stem)
    put('reference/cli.md', text)

def recipes():
    ns = pure_policy()
    settings = [ns['recipe'](d) for d in [1000, 864000, 31536000]]
    text = '# Recipe settings\n\nGenerated from `engine/profiles.py` and `engine/r5_policy.py::recipe`. '
    text += 'The columns evaluate representative durations; SHORT validation changes above 1300 s. '
    text += 'These are recipe settings, not a claim that every legacy product used R5.\n\n'
    text += '| Setting | SHORT | MEDIUM | LONG |\n|---|---|---|---|\n'
    text += '| Duration | ≤100000 s | >100000 s and ≤2592000 s | >2592000 s |\n'
    for key in ['release', 'validation']:
        text += '| ' + key + ' | ' + ' | '.join(str(s[key]) for s in settings) + ' |\n'
    for key in sorted(set().union(*(s['settings'] for s in settings))):
        text += '| `' + key + '` | ' + ' | '.join('`' + json.dumps(s['settings'].get(key, 'not set')) + '`' for s in settings) + ' |\n'
    text += '\n`ul_method` is an inherited legacy profile setting. R5 measurements call the product kernel: '
    text += 'the displayed UL uses `ul95_profile`; the Bayesian result is a separate diagnostic. '
    text += 'MEDIUM freezes nuisances. LONG retains SN-r3 freedoms. See [Recipes and validation](../guides/recipes.md).\n\n'
    text += '## Class horizons\n\n| Family | Stored policy |\n|---|---|\n'
    for k, v in ns['CLASS_TABLE'].items(): text += f'| {k} | `{json.dumps(v)}` |\n'
    text += '\nSource: ' + source_link('engine/r5_policy.py') + '.\n'
    put('reference/recipes.md', text)

def esc(value):
    return str(value).replace('|', '\\|').replace('\n', ' ')

def inventory(value, prefix=''):
    rows = []
    if isinstance(value, dict):
        for k, v in value.items(): rows.extend(inventory(v, prefix + '.' + k if prefix else k))
    elif isinstance(value, list):
        rows.append((prefix, 'array', f'{len(value)} entries'))
        if value and isinstance(value[0], dict): rows.extend(inventory(value[0], prefix + '[0]'))
    else:
        shown = json.dumps(value, ensure_ascii=False)
        rows.append((prefix, type(value).__name__, shown if len(shown) < 160 else shown[:157] + '…'))
    return rows

def records():
    schema = json.loads((W / 'engine/product.schema.json').read_text())
    text = '# Product record schema\n\n## Legacy product records (1.0)\n\n'
    text += 'Generated from [the JSON schema](../_static/source/engine/product.schema.json). '
    text += 'The schema disallows additional top-level fields. Nested `numbers` is product-specific.\n\n'
    text += '| Field | Required | Definition |\n|---|---|---|\n'
    for k, v in schema['properties'].items():
        text += f'| `{k}` | {k in schema["required"]} | `{esc(json.dumps(v))}` |\n'
    real = GALLERY / 'data/real_p3/r5_products/bc5b6d27cce71644cae163de/1000_bin/POSITION/r1/record.json'
    record = json.loads(real.read_text())
    text += '\n## R5 records (r5.1)\n\nR5 has a separate record shape, constructed by '
    text += source_link('engine/r5_products.py') + '. The legacy JSON schema does not validate it. '
    text += 'This table is an inventory of an actual P3 POSITION record, not an invented schema.\n\n'
    text += '| Field | Observed type |\n|---|---|\n'
    for k, v in record.items(): text += f'| `{k}` | {type(v).__name__} |\n'
    text += '\nSource: [P3 bin POSITION record](../_static/gallery/' + str(real.relative_to(GALLERY)) + ').\n'
    put('reference/schema.md', text)
    selected = {}
    for product in PRODUCTS:
        event = 'SN2017egm' if product in ('POSITION', 'SPECTRUM') else 'AT2026nlu'
        path = GALLERY / f'data/live/products/{event}/{product}/{product}.json'
        r = json.loads(path.read_text())
        selected[product] = str(path.relative_to(GALLERY))
        text = f'Generated from [{event} {product} r{r["revision"]}](../_static/gallery/{path.relative_to(GALLERY)}). '
        text += f'Record status: `{r["status"]}`; maturity: `{r["finality"]}`. This is a frozen demonstration record.\n\n'
        text += '<details><summary>Inspect the generated field and file inventory</summary>\n\n'
        text += '| Number field | Type | Stored example |\n|---|---|---|\n'
        for k, typ, value in inventory(r['numbers']):
            text += f'| `{k}` | {typ} | `{esc(value)}` |\n'
        text += '\nArrays of objects show their first element below the array count. The linked JSON retains all elements.\n\n'
        text += '| Retained file role | Filename | SHA256 |\n|---|---|---|\n'
        for f in r.get('files', []):
            text += f'| {esc(f["role"])} | `{Path(f["path"]).name}` | `{f["sha256"]}` |\n'
        text += '\nThe full record stores each original path, byte count and checksum. '
        text += 'The published gallery uses repository-relative provenance paths; original hashes identify the frozen inputs.\n'
        text += '\n</details>\n'
        put('_generated/' + product.lower() + '_record.md', text)
    put('record_sources.json', json.dumps(selected, indent=2) + '\n')

def environment():
    text = '## Environment reads in the source\n\nGenerated from literal environment access and policy-name occurrences in `engine/*.py`. '
    text += 'Expressions are quoted from the source; they are not evaluated during the build.\n\n'
    text += '| Variable | Source | Expression |\n|---|---|---|\n'
    found = set()
    for path in sorted((W / 'engine').glob('*.py')):
        for i, line in enumerate(path.read_text().splitlines(), 1):
            if 'environ' not in line and "_count('" not in line: continue
            for name in re.findall(r"['\"]((?:RUBINLAT_|ORCUS_|LASAIR_|CONDA_)[A-Z_]+)['\"]", line):
                key = (name, path.name, i)
                if key in found: continue
                found.add(key)
                text += f'| `{name}` | {source_link("engine/" + path.name, i)} | `{esc(line.strip())}` |\n'
    put('_generated/environment.md', text)

def api():
    text = '# Python API index\n\nGenerated signatures and docstrings from the source AST. '
    text += 'These internal interfaces are not a stable external API. Science calls require prepared inputs and the pipeline locking contract.\n\n'
    for name in ['r5_policy', 'r5_maturity', 'r5_render', 'r5_products', 'product_likelihood', 'product_science', 'products']:
        path = 'engine/' + name + '.py'
        text += '## ' + name + '\n\nSource: ' + source_link(path) + '.\n\n'
        for n in ast.parse((W / path).read_text()).body:
            if isinstance(n, ast.FunctionDef) and not n.name.startswith('_'):
                text += '```python\n' + 'def ' + n.name + '(' + ast.unparse(n.args) + ')\n```\n\n'
                doc = ast.get_docstring(n)
                if doc: text += doc + '\n\n'
    put('reference/api.md', text)

def generate(destination):
    global DOCS, GALLERY
    DOCS = Path(destination)
    GALLERY = DOCS / '_static/gallery'
    for path in sorted((W / 'engine').glob('*.py')) + [W / 'engine/product.schema.json']:
        dest = DOCS / '_static/source' / path.relative_to(W)
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, dest)
    cli(); recipes(); records(); environment(); api()

def setup(app):
    from publish import stage_sources, finish_publication
    # After Sphinx validates the original config, before it constructs Project/Env.
    app.connect('config-inited', stage_sources, priority=900)
    app.connect('build-finished', finish_publication, priority=900)
    return {'version': '2', 'parallel_read_safe': False, 'parallel_write_safe': False}

if __name__ == '__main__':
    raise SystemExit('Reference generation is part of the Sphinx output staging step.')
