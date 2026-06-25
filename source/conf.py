# -- Embedded Linux Journal — Sphinx configuration ---------------------------
# Documentation of my study and preparation as a remote embedded Linux
# developer. Written in Markdown (MyST), built with Sphinx.

project = "Embedded Linux Journal"
author = "Arturo"
copyright = "2026, Arturo"
release = "0.1"

# -- Extensions ---------------------------------------------------------------
extensions = [
    "myst_parser",            # Markdown instead of reStructuredText
    "sphinx_copybutton",      # copy button on command blocks
    "sphinx_design",          # cards, grids, tabs
    "sphinxcontrib.mermaid",  # diagrams as code
]

# -- MyST: Markdown extensions ------------------------------------------------
myst_enable_extensions = [
    "colon_fence",    # admonitions with ::: instead of ```{...}
    "deflist",        # definition lists
    "fieldlist",      # field lists
    "substitution",   # reusable variables
    "tasklist",       # - [ ] checkboxes
    "attrs_inline",   # inline attributes
]
myst_heading_anchors = 3      # auto anchors up to H3

# Global substitutions: edit once, reflected across the whole site.
myst_substitutions = {
    "board": "BeaglePlay",
    "yocto": "Scarthgap 5.0",
    "kernel": "Linux 6.6",
}

# -- General ------------------------------------------------------------------
templates_path = ["_templates"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

# -- HTML ---------------------------------------------------------------------
html_theme = "furo"           # modern, clean, Read the Docs-style theme
html_static_path = ["_static"]
html_title = "Embedded Linux Journal"

# Adjust the user if your GitHub handle is not "sano".
html_theme_options = {
    "source_repository": "https://github.com/sano/embedded-linux-journal",
    "source_branch": "main",
    "source_directory": "source/",
}
