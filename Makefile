UV           ?= uv
SPHINXBUILD  ?= $(UV) run --locked sphinx-build
SPHINXOPTS   ?=
SOURCEDIR    ?= source
BUILDDIR     ?= _build
PAGESDIR     := $(BUILDDIR)/pages

.PHONY: help check pages Makefile

help:
	$(SPHINXBUILD) -M help "$(SOURCEDIR)" "$(BUILDDIR)"
	@printf '%s\n' '  check       to build HTML and fail on Sphinx warnings' '  pages       to build the GitHub Pages artifact'

check:
	$(SPHINXBUILD) -M html "$(SOURCEDIR)" "$(BUILDDIR)" --fail-on-warning --nitpicky $(SPHINXOPTS)

pages:
	$(SPHINXBUILD) -b html -d "$(BUILDDIR)/pages-doctrees" --fail-on-warning --nitpicky $(SPHINXOPTS) "$(SOURCEDIR)" "$(PAGESDIR)/build/html"
	cp index.html "$(PAGESDIR)/index.html"

%: Makefile
	$(SPHINXBUILD) -M $@ "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS)
