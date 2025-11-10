# Makefile para generar documentación Sphinx

# Puedes establecer estas variables desde la línea de comandos, y también
# desde el entorno para el primer dos.
SPHINXOPTS    ?=
SPHINXBUILD   ?= sphinx-build
SOURCEDIR     = .
BUILDDIR      = _build

# Ayuda
help:
	@echo "Por favor usa 'make <target>' donde <target> es uno de"
	@echo "  html       para hacer archivos HTML independientes"
	@echo "  dirhtml    para hacer archivos HTML con directorios"
	@echo "  singlehtml para hacer un único gran archivo HTML"
	@echo "  text       para hacer archivos de texto"
	@echo "  clean      para limpiar archivos generados"

.PHONY: help Makefile

# Captura todos los targets con el pattern rule abajo.
# El "%" dice qué coincidir con cualquier cosa después del "make".
# La variable "$@" contiene el nombre del target.

%: Makefile
	@$(SPHINXBUILD) -M $@ "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS) $(O)

clean:
	rm -rf $(BUILDDIR)/*
