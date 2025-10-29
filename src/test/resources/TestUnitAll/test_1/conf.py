# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html
import sys
import inspect
import json
from pathlib import Path
from datetime import datetime

# sphinx
import sphinx.util
from sphinx.application import Sphinx
from sphinx.config import Config
from sphinx.util import Tee

# mlx.traceability
import mlx.traceability

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

logger = sphinx.util.logging.getLogger(__name__)
logger.info('-- bgn')

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    'sphinx.ext.autosectionlabel',
    'linuxdoc.rstFlatTable',
    'mlx.traceability',
    'exqudens.sphinx.builder'
]

templates_path = []
exclude_patterns = []

# -- Options for AUTO_SECTION_LABEL output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/extensions/autosectionlabel.html#configuration

autosectionlabel_prefix_document = True

# -- Options for TRACEABILITY output -------------------------------------------------
# https://melexis.github.io/sphinx-traceability-extension/configuration.html#configuration

traceability_render_relationship_per_item = False
traceability_notifications = {
    'undefined-reference': 'UNDEFINED_REFERENCE'
}

def traceability_inspect_item(name, collection):
    try:
        pass
    except Exception as e:
        logger.info(e, exc_info=True)
        raise e

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'alabaster'
html_static_path = [str(Path(mlx.traceability.__file__).parent.joinpath('assets'))]

# -- Project setup -----------------------------------------------------
def project_config_inited(app: Sphinx, config: Config) -> None:
    try:
        logger.info(f"-- [{inspect.currentframe().f_code.co_name}] bgn")

        #logger.info(f"-- [{inspect.currentframe().f_code.co_name}] config.project_builder: '{config.project_builder}'")
        #logger.info(f"-- [{inspect.currentframe().f_code.co_name}] config.project_subprojects: {config.project_types}")

        project_dir: str = Path(__file__).parent.parent.as_posix()
        logger.info(f"-- [{inspect.currentframe().f_code.co_name}] project_dir: '{project_dir}'")

        config.project = 'test_1'
        logger.info(f"-- [{inspect.currentframe().f_code.co_name}] config.project: '{config.project}'")

        config.release = "0.0.1"
        logger.info(f"-- [{inspect.currentframe().f_code.co_name}] config.release: '{config.release}'")

        config.copyright = '2023, exqudens'
        logger.info(f"-- [{inspect.currentframe().f_code.co_name}] config.copyright: '{config.copyright}'")

        config.author = 'exqudens'
        logger.info(f"-- [{inspect.currentframe().f_code.co_name}] config.author: '{config.author}'")

        #rst_prolog = '.. |project| replace:: ' + project + '\n\n'
        #rst_prolog += '.. |release| replace:: ' + release + '\n\n'

        config.include_patterns = []
        config.exclude_patterns = []

        if not config.include_patterns:
            config.include_patterns.append('**')

        logger.info(f"-- [{inspect.currentframe().f_code.co_name}] end")
    except Exception as e:
        logger.info(e, exc_info=True)
        raise e

def project_build_finished(app: Sphinx, exception: None | Exception) -> None:
    try:
        logger.info(f"-- [{inspect.currentframe().f_code.co_name}] bgn")

        # TODO

        logger.info(f"-- [{inspect.currentframe().f_code.co_name}] end")
    except Exception as e:
        logger.info(e, exc_info=True)
        raise e

def setup(app: Sphinx):
    try:
        app.connect('config-inited', project_config_inited)
        app.connect('build-finished', project_build_finished)
    except Exception as e:
        logger.info(e, exc_info=True)
        raise e

logger.info('-- end')
