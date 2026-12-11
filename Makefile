UV           ?= uv
SPHINXBUILD  ?= $(UV) run --locked sphinx-build
SPHINXOPTS   ?=
SOURCEDIR    ?= source
BUILDDIR     ?= _build
PAGESDIR     := $(BUILDDIR)/pages

.PHONY: help check pages check-pages Makefile

help:
	$(SPHINXBUILD) -M help "$(SOURCEDIR)" "$(BUILDDIR)"
	@printf '%s\n' '  check       to build HTML and fail on Sphinx warnings' '  pages       to build the GitHub Pages artifact'
	@printf '%s\n' '  check-pages to build and verify the GitHub Pages artifact'

check:
	$(SPHINXBUILD) -M html "$(SOURCEDIR)" "$(BUILDDIR)" --fail-on-warning --nitpicky $(SPHINXOPTS)

pages:
	$(SPHINXBUILD) -b html -d "$(BUILDDIR)/pages-doctrees" --fail-on-warning --nitpicky $(SPHINXOPTS) "$(SOURCEDIR)" "$(PAGESDIR)/build/html"
	cp index.html "$(PAGESDIR)/index.html"

check-pages: pages
	$(UV) run --locked python scripts/check_pages.py "$(PAGESDIR)"

%: Makefile
	$(SPHINXBUILD) -M $@ "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS)
