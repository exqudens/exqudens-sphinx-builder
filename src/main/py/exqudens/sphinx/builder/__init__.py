from sphinx.application import Sphinx

from exqudens.sphinx.builder.exqudens_sphinx_builder import ExqudensSphinxBuilder

def setup(app: Sphinx):
    app.add_builder(ExqudensSphinxBuilder)
