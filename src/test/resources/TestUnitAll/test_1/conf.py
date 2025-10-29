# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html
import inspect
import json
from pathlib import Path

# sphinx
import sphinx.util
from sphinx.application import Sphinx
from sphinx.config import Config
#from sphinx.io import read_doc as sphinx_io_read_doc

# mlx.traceability
import mlx.traceability
from mlx.traceability import TraceableCollection
from mlx.traceability import TraceableItem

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

traceability_render_relationship_per_item: bool = False
traceability_notifications: dict[str, str] = {'undefined-reference': 'UNDEFINED_REFERENCE'}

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

        def traceability_inspect_item(name: str, collection: TraceableCollection) -> None:
            try:
                item: None | TraceableItem = collection.get_item(name)

                if not item:
                    return None

                item_identifier: str = str(item.identifier)
                item_content: str = str(item.content)

                config.xlsx_traceability_items_content[item_identifier] = item_content
            except Exception as e:
                logger.info(e, exc_info=True)
                raise e

        config.traceability_inspect_item = traceability_inspect_item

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

        #tmp: dict[str, str] = app.config.xlsx_traceability_items_content
        #sphinx_io_read_doc(app=app, env=None, filename='index.rst')

        result: dict[str, str] = app.config.xlsx_traceability_items_content
        result_json: str = json.dumps(result, indent=4)

        Path(app.outdir).mkdir(parents=True, exist_ok=True)
        Path(app.outdir).joinpath('traceability-item-content.json').write_bytes(result_json.encode())

        logger.info(f"-- [{inspect.currentframe().f_code.co_name}] end")
    except Exception as e:
        logger.info(e, exc_info=True)
        raise e

def setup(app: Sphinx):
    try:
        app.add_config_value('xlsx_traceability_items_content', dict(), True)

        app.connect('config-inited', project_config_inited)
        app.connect('build-finished', project_build_finished)
    except Exception as e:
        logger.info(e, exc_info=True)
        raise e

logger.info('-- end')
