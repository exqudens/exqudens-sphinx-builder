from logging import LoggerAdapter
from logging import getLogger as logging_get_logger
from pathlib import Path

class UtilsForTest:
    """
    UtilsForTest class.
    """
    __logger: LoggerAdapter = logging_get_logger('.'.join([__name__, __qualname__]))

    @classmethod
    def get_project_dir(cls) -> str:
        try:
            return Path(__file__).parent.parent.parent.parent.as_posix()
        except Exception as e:
            cls.__logger.info(e, exc_info=True)
            raise e

    @classmethod
    def get_test_input_dir(cls, test_group: None | str | object, test_case: None | str | object) -> str:
        try:
            if test_group is None:
                raise Exception(f"'test_group' is none")
            elif not isinstance(test_group, str):
                raise Exception(f"'test_group' is not an instance of 'str'")
            elif len(test_group) == 0:
                raise Exception(f"'test_group' is empty")

            if test_case is None:
                raise Exception(f"'test_case' is none")
            elif not isinstance(test_case, str):
                raise Exception(f"'test_case' is not an instance of 'str'")
            elif len(test_case) == 0:
                raise Exception(f"'test_case' is empty")

            return Path(cls.get_project_dir()).joinpath('src', 'test', 'resources', test_group, test_case).as_posix()
        except Exception as e:
            cls.__logger.info(e, exc_info=True)
            raise e

    @classmethod
    def get_test_output_dir(cls, test_group: None | str | object, test_case: None | str | object) -> str:
        try:
            if test_group is None:
                raise Exception(f"'test_group' is none")
            elif not isinstance(test_group, str):
                raise Exception(f"'test_group' is not an instance of 'str'")
            elif len(test_group) == 0:
                raise Exception(f"'test_group' is empty")

            if test_case is None:
                raise Exception(f"'test_case' is none")
            elif not isinstance(test_case, str):
                raise Exception(f"'test_case' is not an instance of 'str'")
            elif len(test_case) == 0:
                raise Exception(f"'test_case' is empty")

            return Path(cls.get_project_dir()).joinpath('build', 'test', 'out', test_group, test_case).as_posix()
        except Exception as e:
            cls.__logger.info(e, exc_info=True)
            raise e
