project = "Yuokada's blog"
copyright = "2025, Yukihiro Okada"
version = "2.0.1"
release = "2026.12.11"

extensions = ["sphinx.ext.autodoc", "myst_parser"]
templates_path = ["_templates"]
source_suffix = {".rst": "restructuredtext", ".md": "markdown"}
root_doc = "index"
pygments_style = "sphinx"

html_theme = "haiku"
html_theme_options = {"body_min_width": "0px"}
htmlhelp_basename = "myhistorydoc"
html_static_path = ["_static"]
html_css_files = ["github-corner.css"]

legacy_redirects = {
    "history": "_history",
    "history2": "_history2",
    "review/little_bets": "bookreview",
    "works/chef": "index",
    "works/consul": "index",
}
html_additional_pages = dict.fromkeys(legacy_redirects, "redirect.html")
html_context = {"legacy_redirects": legacy_redirects}

latex_documents = [
    ("index", "myhistory.tex", "my history Documentation", "Yukihiro Okada", "manual"),
]
man_pages = [
    ("index", "myhistory", "my history Documentation", ["Yukihiro Okada"], 1),
]
texinfo_documents = [
    (
        "index",
        "myhistory",
        "my history Documentation",
        "Yukihiro Okada",
        "myhistory",
        "One line description of project.",
        "Miscellaneous",
    ),
]
