import logging

from src.stdlib.logging.moduleA import run_module_a
from src.stdlib.logging.moduleB import run_module_b


def set_logging() -> None:
    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s:%(message)s"
    )
    logging.getLogger("src.stdlib.logging.moduleA").setLevel(logging.DEBUG)
    logging.getLogger("src.stdlib.logging.moduleB").setLevel(logging.WARNING)


if __name__ == "__main__":
    set_logging()
    logging.info("日志开启")
    run_module_a()
    run_module_b()
