import inspect
import shutil
from logging import LoggerAdapter
from logging import getLogger as logging_get_logger
from pathlib import Path

from sphinx.cmd.build import main as sphinx_cmd_build_main

from utils_for_test import UtilsForTest

class TestUnitAll:
    """
    TestUnitAll class.
    """
    __logger: LoggerAdapter = logging_get_logger('.'.join([__name__, __qualname__]))

    def test_1(self) -> None:
        try:
            self.__logger.info("bgn")

            test_group_name: str = self.__class__.__name__
            test_case_name: str = inspect.currentframe().f_code.co_name
            test_input_dir: str = UtilsForTest.get_test_input_dir(test_group_name, test_case_name)
            test_output_dir: str = UtilsForTest.get_test_output_dir(test_group_name, test_case_name)

            if Path(test_output_dir).exists():
                shutil.rmtree(test_output_dir)

            Path(test_output_dir).mkdir(parents=True)

            expected: int = 0
            actual: int = sphinx_cmd_build_main([
                '-E',
                '-W',
                '-b', 'xlsx',
                test_input_dir,
                test_output_dir
            ])

            assert expected == actual

            self.__logger.info("end")
        except Exception as e:
            self.__logger.info(e, exc_info=True)
            raise e
