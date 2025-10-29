from logging import LoggerAdapter
from typing import Iterable

from docutils.nodes import document
from sphinx.application import Sphinx
from sphinx.builders import Builder
from sphinx.environment import BuildEnvironment
from sphinx.util.logging import getLogger as sphinx_util_logging_get_logger

class ExqudensSphinxBuilder(Builder):
    """
    ExqudensSphinxBuilder class.
    """
    name = 'xlsx'
    format = 'xlsx'

    __logger: LoggerAdapter = sphinx_util_logging_get_logger('.'.join([__name__, __qualname__]))

    def __init__(self, app: Sphinx, env: None | BuildEnvironment = None) -> None:
        try:
            super().__init__(app, env)
        except Exception as e:
            self.__logger.info(e, exc_info=True)
            raise e

    def get_outdated_docs(self) -> str | Iterable[str]:
        try:
            return 'pass'
        except Exception as e:
            self.__logger.info(e, exc_info=True)
            raise e

    def get_target_uri(self, docname: str, typ: str = None) -> str:
        try:
            return docname
        except Exception as e:
            self.__logger.info(e, exc_info=True)
            raise e

    def prepare_writing(self, docnames: set[str]) -> None:
        try:
            pass
        except Exception as e:
            self.__logger.info(e, exc_info=True)
            raise e

    def write_doc(self, docname: str, doctree: document) -> None:
        try:
            pass
        except Exception as e:
            self.__logger.info(e, exc_info=True)
            raise e
