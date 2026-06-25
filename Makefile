# Recipe lines start with ">" instead of a TAB, so editor tab-expansion
# (e.g. nvim's expandtab) can't break this file.
.RECIPEPREFIX := >

# Prefer the venv's binaries when a .venv exists; fall back to system installs.
SPHINXBUILD ?= $(if $(wildcard .venv/bin/sphinx-build),.venv/bin/sphinx-build,sphinx-build)
AUTOBUILD   ?= $(if $(wildcard .venv/bin/sphinx-autobuild),.venv/bin/sphinx-autobuild,sphinx-autobuild)
SOURCEDIR    = source
BUILDDIR     = build

html:
> $(SPHINXBUILD) -b html "$(SOURCEDIR)" "$(BUILDDIR)/html"

serve:
> $(AUTOBUILD) "$(SOURCEDIR)" "$(BUILDDIR)/html"

clean:
> rm -rf "$(BUILDDIR)"

.PHONY: html serve clean
