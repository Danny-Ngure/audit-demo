# Sphinx configuration.
# Every setting here is read by sphinx-build at the start of a build.

project = "Web Audit Handbook"
author = "Dan Ngure"
copyright = "2026, Dan Ngure"
release = "1.0"

# Extensions are optional features. These two are bundled with Sphinx:
#   autosectionlabel  lets you link to any section by its title
#   extlinks          lets you write :wcag:`1.4.3` instead of a full URL
extensions = [
    "sphinx.ext.autosectionlabel",
    "sphinx.ext.extlinks",
]
autosectionlabel_prefix_document = True

extlinks = {
    "wcag": (
        "https://www.w3.org/WAI/WCAG21/Understanding/%s.html",
        "WCAG %s",
    ),
}

templates_path = ["_templates"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

# Furo is a third-party theme. Installed with: pip install furo
html_theme = "furo"
html_static_path = ["_static"]
html_title = "Web Audit Handbook"
html_show_sphinx = False

html_theme_options = {
    "source_repository": "https://github.com/Danny-Ngure/audit-demo/",
    "source_branch": "main",
    "source_directory": "docs/",
}
