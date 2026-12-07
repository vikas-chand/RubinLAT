from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / '_ext'))
sys.path.insert(0, str(HERE.parent))
project = 'RubinLAT'
author = 'Vikas Chand and RubinLAT contributors'
copyright = '2026, Vikas Chand and RubinLAT contributors'
version = release = 'development'
extensions = ['myst_parser', 'nbsphinx', 'sphinx.ext.mathjax', 'build_reference',
              'sphinx_rtd_dark_mode', 'sphinx_copybutton', 'sphinx_gallery.load_style']
source_suffix = {'.md': 'markdown', '.rst': 'restructuredtext', '.ipynb': 'jupyter_notebook'}
exclude_patterns = ['_build', '_static', '_generated', 'BUILD_REPORT.md', '**/.ipynb_checkpoints']
# Read the Docs theme in dark mode, as used by threeML (threeml.readthedocs.io).
html_theme = 'sphinx_rtd_theme'
default_dark_mode = True
html_title = 'RubinLAT follow-up products'
html_static_path = ['_static']
html_css_files = ['rubinlat.css']
html_logo = '_static/logo_emblem.svg'
html_theme_options = {'logo_only': False, 'collapse_navigation': True, 'navigation_depth': 4,
                      'prev_next_buttons_location': 'bottom', 'style_nav_header_background': '#102b38'}
nbsphinx_thumbnails = {'examples/seeded-search': '_static/examples/position.png',
                       'examples/package': '_static/examples/data.png'}
myst_enable_extensions = ['colon_fence', 'dollarmath']
myst_heading_anchors = 3
nbsphinx_execute = 'never'
nbsphinx_allow_errors = False
nbsphinx_requirejs_path = ''
# The notebook uses Unicode prose and rendered figure labels, with no math cells.
# Do not load a remote MathJax asset merely because a notebook is present.
nbsphinx_assume_equations = False
# Raw page sources have source-relative links; publish rendered pages instead.
html_show_sourcelink = False
html_copy_source = False
html_last_updated_fmt = None
