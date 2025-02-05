#
# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: Copyright (c) 2024 - 2025 -- Lars Heuer
#
"""
Configuration file for the Sphinx documentation builder.

https://www.sphinx-doc.org/en/master/usage/configuration.html
"""
import os
import re


def gabbia_version():
    m = None
    with open(os.path.join(os.path.abspath('..'), 'gabbia.py')) as f:
        m = re.search(r'^__version[^"\']+["\']([^"\']+)["\']', f.read(), flags=re.MULTILINE)
    return m.group(1) if m else 'INVALID'


project = 'Gabbia – A Wayland kiosk'
copyright = '2024 - 2025, Lars Heuer'
author = 'Lars Heuer'
version = gabbia_version()

extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.intersphinx',
]

intersphinx_mapping = {'python': ('https://docs.python.org/3', None),
                       'pywayland': ('https://pywayland.readthedocs.io/en/latest/', None)}

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']

source_suffix = '.rst'

html_theme = 'furo'
html_title = f'{project} {version}'
html_static_path = ['_static']
html_theme_options = {
    'globaltoc_collapse': False
}

pygments_dark_style = 'lightbulb'

# One entry per manual page. List of tuples
# (source start file, name, description, authors, manual section).
man_pages = [
    ('man/gabbia', 'gabbia', 'Gabbia - A Wayland kiosk', '', 1),
]
