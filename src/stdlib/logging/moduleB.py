import logging

logger = logging.getLogger(__name__)


def run_module_b():
    logger.debug("调试信息")
    logger.info("基础信息")
    logger.warning("警告信息")
