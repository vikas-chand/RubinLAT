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
    return f'[{Path(path).name}{suffix}](../_static/source/{path})'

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
                # These modules use script-style imports (`from paths import ...`), which only
                # resolve when run as a script; `python -m` fails once a real run starts.
                script_style = {'engine/rubinlat_search.py', 'engine/fetch.py', 'engine/connector.py'}
                parser.prog = ('python ' + filename if filename in script_style
                               else 'python -m ' + filename[:-3].replace('/', '.'))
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
    text = '# Command-line reference\n\nUse these commands from the repository root in a prepared '
    text += '[science environment](../installation.md#prepare-a-science-environment). '
    text += 'Start with [Running the pipeline](../using/pipeline.md) for scheduling and recovery.\n\n'
    text += 'Help and defaults are extracted from the argument parsers without importing the engine or running a command. '
    text += '[Configuration](configuration.md) explains how environment values are resolved. '
    text += 'Commands that acquire data or build products can write files and run Fermitools; `--help` only displays usage.\n\n'
    for filename in ['engine/rubinlat_orcus.py', 'engine/rubinlat_search.py', 'engine/rubinlat_run.py', 'engine/fetch.py', 'engine/connector.py']:
        parser = parser_for(filename)
        text += f'## {Path(filename).stem}\n\nSource: {source_link(filename)}.\n\n'
        def emit(p, label):
            nonlocal text
            text += f'### {label}\n\n```text\n{p.format_help().rstrip()}\n```\n\n'
            arguments = [a for a in p._actions if not isinstance(a, argparse._SubParsersAction) and a.dest != 'help']
            if arguments:
                text += '| Argument | Default | Required |\n|---|---|---|\n'
            for a in arguments:
                text += f'| `{", ".join(a.option_strings) or a.dest}` | `{a.default!r}` | {"Yes" if a.required else "No"} |\n'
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
    text = '''# Recipe settings

Each bin and cumulative window receives a recipe according to its own duration. Use this reference to inspect the numerical settings; [Analysis recipes and validation limits](../guides/recipes.md) explains their scientific scope.

## Recipe selection

| Recipe | Window duration | Validation scope |
|---|---|---|
| SHORT | ≤100000 s | GRB reference duration domain through 1300 s; longer windows are `NOT_VALIDATED` because the model has no 4FGL field sources. |
| MEDIUM | >100000 s and ≤2592000 s (30 d) | `NOT_VALIDATED`: no reference reproduction with fixed nuisance parameters. |
| LONG | >2592000 s (30 d) | `NOT_VALIDATED`: the reference reproduction failed. |

## Numerical settings

The table evaluates representative durations of **1000 s**, **864000 s** and **31536000 s**. Values are extracted from the analysis profiles and recipe selector during the documentation build. `"not set"` means a key is absent; `null` is an explicit stored value. They are not interchangeable.

The primary checkpoint measurement fixes **Γ=2** even where an inherited profile contains `target_index_free=true`. Its displayed upper limit is `ul95_profile`; `ul_method=bayesian_calc_int_95` is an inherited profile value, and the Bayesian result is a separate diagnostic. MEDIUM fixes nuisance parameters; LONG retains free diffuse normalizations and catalog normalizations within 3°.

<details><summary>Show all numerical settings and stored profile identifiers</summary>

| Setting | SHORT | MEDIUM | LONG |
|---|---|---|---|
'''
    for key in sorted(set().union(*(s['settings'] for s in settings))):
        text += '| `' + key + '` | ' + ' | '.join('`' + json.dumps(s['settings'].get(key, 'not set')) + '`' for s in settings) + ' |\n'
    text += '''
</details>

Source: [analysis profiles](../_static/source/engine/profiles.py), [recipe selector](../_static/source/engine/r5_policy.py) and [measurement implementation](../_static/source/engine/r5_recipes.py).

## Class horizons

The class determines the planned follow-up stop. A stored stop does not make an event eligible on its own: its classification, time origin and optical bracket must also meet the admission rules.

| Class | Planned stop (s) | Scheduling status |
|---|---|---|
'''
    notes = {
        'F1': 'Eligible with a supported trigger and resolved time origin.',
        'F2': 'Eligible with a supported trigger and resolved time origin.',
        'F3': 'Eligible when the optical admission rules are met.',
        'F4': 'Eligible when the optical admission rules are met.',
        'F5': 'Uses first detection; a peak-minus-30 d clock remains unresolved.',
        'F6': 'Eligible when the optical admission rules are met.',
        'F7': 'Held: required class policy remains unresolved.',
        'F8': 'Held: peak or classification clock is missing.',
        'F9': 'Held: peak time is missing.',
    }
    for key, value in ns['CLASS_TABLE'].items():
        text += f'| {value["label"]} | {value["t_stop_s"]} | {notes[key]} |\n'
    text += '''
GCN routing recognizes WXT as FXT and GBM, Swift or SVOM as GRB. Optical routing recognizes afterglow/orphan, SLSN, IIn and core-collapse supernova families; the held classes above retain their planned values for reference. Multiple recognized optical families cause a classification-conflict hold. Broker probabilities are not combined into a mixed cadence.

Unknown streams, unknown classes and missing optical brackets default to `hold`. Explicit policy options allow a `10 d floor` or a `365 d generic ladder` for those cases. They do not override a conflicting classification, a missing or conflicting trigger time, or the held class policies above. See [Configuration](configuration.md).

Source: [class selection, admission and scheduling](../_static/source/engine/r5_policy.py).
'''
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

def display_record_value(value, field=''):
    """Round example measurements for display; never change scientific inputs."""
    if isinstance(value, float) and math.isfinite(value):
        if any(part in field.lower() for part in ('met_', '_met', 'horizon')):
            return f'{value:.3f}'
        if 'mjd' in field.lower():
            return f'{value:.8f}'
        return f'{value:.5g}'
    if isinstance(value, str):
        if value == 'R2: no SN triplet search in phase 2':
            value = 'No supernova photon-triplet search for this product'
        elif '/' in value and ('RubinLAT_data/' in value or value.startswith(('/Users/', '/home/'))):
            value = Path(value).name + ' (input location retained in the record)'
    return json.dumps(value, ensure_ascii=False)


def polish_inventory(text):
    """Keep field names and rows; remove process prose from saved inventories."""
    text = re.sub(r'<!-- availability -->.*?<!-- /availability -->\n*', '', text, flags=re.S)
    text = text.replace('Generated from [', 'Example record: [')
    text = text.replace('This is a frozen demonstration record.',
                        'This is a previously computed example, not a live follow-up result.')
    text = text.replace('Inspect the generated field and file inventory', 'Inspect fields and associated files')
    text = text.replace('| Number field | Type | Stored example |', '| Number field | Type | Example value (rounded) |')
    lines = []
    for line in text.splitlines():
        match = re.fullmatch(r'\| `([^`]+)` \| (float|str) \| `(.*)` \|', line)
        if match:
            field, kind, value = match.groups()
            try:
                shown = display_record_value(json.loads(value.replace('\\|', '|')), field)
            except (ValueError, TypeError):
                shown = value
            line = f'| `{field}` | {kind} | `{esc(shown)}` |'
        lines.append(line)
    text = '\n'.join(lines) + '\n'
    text = re.sub(r'Arrays of objects show their first element.*?\n',
                  'Arrays show their length and the fields of the first object. '
                  'The complete product record retains all elements and full numerical precision.\n', text)
    text = re.sub(r'The full record stores each original path.*?(?=\n\n|\n</details>)',
                  'The product record retains file locations, byte counts and SHA256 checksums. '
                  'Original-input checksums and publication-copy checksums have different roles; '
                  'see [provenance](../guides/provenance.md).', text, flags=re.S)
    return text


def replace_table(text, heading, rows):
    """Refresh generated table rows while retaining the surrounding user guide."""
    pattern = re.escape(heading) + r'\n(?:\|[^\n]*\n)+'
    replacement = heading + '\n' + rows
    if len(re.findall(pattern, text)) != 1:
        raise ValueError('Expected exactly one generated table: ' + heading)
    return re.sub(pattern, lambda _: replacement, text)


def records():
    schema = json.loads((W / 'engine/product.schema.json').read_text())
    page = (DOCS / 'reference/schema.md').read_text()
    rows = '|---|---|---|\n'
    for key, value in schema['properties'].items():
        rows += f'| `{key}` | {key in schema["required"]} | `{esc(json.dumps(value))}` |\n'
    page = replace_table(page, '| Field | Required | Definition |', rows)
    real = GALLERY / 'data/real_p3/r5_products/bc5b6d27cce71644cae163de/1000_bin/POSITION/r1/record.json'
    missing_gallery = not GALLERY.exists()
    if real.is_file():
        record = json.loads(real.read_text())
        rows = '|---|---|\n' + ''.join(f'| `{k}` | {type(v).__name__} |\n' for k, v in record.items())
        page = replace_table(page, '| Field | Observed type |', rows)
    elif not missing_gallery:
        raise FileNotFoundError('The installed gallery is incomplete: ' + str(real.relative_to(DOCS)))
    # With no export, the checked-in example inventory remains explicitly an
    # example, not a newly extracted schema or a validated scientific record.
    put('reference/schema.md', page)
    selected = {}
    for product in PRODUCTS:
        event = 'SN2017egm' if product in ('POSITION', 'SPECTRUM') else 'AT2026nlu'
        path = GALLERY / f'data/live/products/{event}/{product}/{product}.json'
        selected[product] = str(path.relative_to(GALLERY))
        output = '_generated/' + product.lower() + '_record.md'
        if missing_gallery:
            text = polish_inventory((DOCS / output).read_text())
            text = ('<!-- availability -->\n'
                    '```{note}\nThe complete product record requires the separate data export. '
                    'The field inventory below is retained with the documentation.\n```\n'
                    '<!-- /availability -->\n\n' + text)
            put(output, text)
            continue
        r = json.loads(path.read_text())
        text = f'Example record: [{event} {product} r{r["revision"]}](../_static/gallery/{path.relative_to(GALLERY)}). '
        text += f'Record status: `{r["status"]}`; maturity: `{r["finality"]}`. '
        text += 'This is a previously computed example, not a live follow-up result.\n\n'
        text += '<details><summary>Inspect fields and associated files</summary>\n\n'
        text += '| Number field | Type | Example value (rounded) |\n|---|---|---|\n'
        for k, typ, value in inventory(r['numbers']):
            try:
                value = display_record_value(json.loads(value), k)
            except (TypeError, ValueError):
                pass
            text += f'| `{k}` | {typ} | `{esc(value)}` |\n'
        text += '\nArrays show their length and the fields of the first object. '
        text += 'The complete product record retains all elements and full numerical precision.\n\n'
        text += '| Retained file role | Filename | SHA256 |\n|---|---|---|\n'
        for f in r.get('files', []):
            text += f'| {esc(f["role"])} | `{Path(f["path"]).name}` | `{f["sha256"]}` |\n'
        text += '\nThe product record retains file locations, byte counts and SHA256 checksums. '
        text += 'Original-input checksums and publication-copy checksums have different roles; '
        text += 'see [provenance](../guides/provenance.md).\n\n</details>\n'
        put(output, text)
    put('record_sources.json', json.dumps(selected, indent=2) + '\n')


def environment():
    text = '## Environment reads in the source\n\nGenerated from literal environment access and policy-name occurrences in `engine/*.py`. '
    text += 'Expressions are quoted from the source; they are not evaluated during the build.\n\n'
    text += '| Variable | Source | Expression |\n|---|---|---|\n'
    found = set()
    for path in sorted((W / 'engine').glob('*.py')):
        for i, line in enumerate(path.read_text().splitlines(), 1):
            if 'environ' not in line and "_count('" not in line: continue
            for name in re.findall(r"['\"]((?:RUBINLAT_|ORCUS_|LASAIR_|CONDA_)[A-Z0-9_]+)['\"]", line):
                key = (name, path.name, i)
                if key in found: continue
                found.add(key)
                text += f'| `{name}` | {source_link("engine/" + path.name, i)} | `{esc(line.strip())}` |\n'
    put('_generated/environment.md', text)

def api():
    text = '''# Python API reference

The command-line interface is the supported entry point for running analyses. These Python interfaces are useful for developers inspecting scheduling, records and product construction; they are internal and may change.

Signatures below are extracted from the source without importing the engine. Science functions require prepared inputs and the pipeline locking contract. Calling a function directly does not replace acquisition, quality, maturity or publication checks. Start with the [CLI reference](cli.md) for supported commands and [record formats](schema.md) for reading saved results.

'''
    modules = {
        'r5_policy': ('Scheduling and recipe selection', 'Build checkpoint ladders, select class horizons and recipes, and decide when extra products are due.'),
        'r5_maturity': ('Data maturity', 'Classify a window as waiting for data, provisional or final from its acquisition evidence.'),
        'r5_render': ('Checkpoint histories and pages', 'Assemble checkpoint measurements into histories and pages, including the flux/upper-limit display rule.'),
        'r5_products': ('Checkpoint records and revisions', 'Read, publish, retire and promote revisioned checkpoint products.'),
        'product_likelihood': ('Likelihood fits and upper limits', 'Evaluate fixed-index measurements, quality checks and profile or Bayesian upper limits.'),
        'product_science': ('Product calculations', 'Build counts images, position maps, light curves, spectra and photon-triplet diagnostics from prepared data.'),
        'products': ('Product construction and commands', 'Resolve events, build requested products and refresh retained presentation artifacts.'),
    }
    summaries = {
        ('r5_render', 'flux_point'): 'Defines the checkpoint light curve’s flux/upper-limit decision; also used to schedule bin maps.',
        ('r5_products', 'coincidence_info'): 'Read the saved coincidence result; an unavailable result is not a successful empty query.',
        ('product_science', 'slsn_neighbor_policy'): 'Applies the SLSN product normalization census while preserving the parent model’s spectral-shape freedoms.',
        ('product_science', 'parse_gtfindsrc'): 'Parses the source-localization output of `gtfindsrc`.',
    }
    for name, (title, purpose) in modules.items():
        path = 'engine/' + name + '.py'
        text += f'## {title}\n\n{purpose}\n\nModule: `engine.{name}`. [View source](../_static/source/{path}).\n\n'
        for n in ast.parse((W / path).read_text()).body:
            if isinstance(n, ast.FunctionDef) and not n.name.startswith('_'):
                text += f'### `{name}.{n.name}`\n\n```python\ndef {n.name}({ast.unparse(n.args)})\n```\n\n'
                doc = summaries.get((name, n.name), ast.get_docstring(n))
                if doc:
                    text += doc + '\n\n'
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
    # Both hooks run in the main process before reading starts and after writing ends,
    # so parallel read/write workers never touch this extension (Read the Docs builds with -j auto).
    return {'version': '2', 'parallel_read_safe': True, 'parallel_write_safe': True}

if __name__ == '__main__':
    raise SystemExit('Reference generation is part of the Sphinx output staging step.')
