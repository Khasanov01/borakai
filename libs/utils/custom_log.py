import logging

logger = logging.getLogger("borakai")
if not logger.handlers:
    h = logging.StreamHandler()
    h.setFormatter(logging.Formatter("%(message)s"))
    logger.addHandler(h)
logger.setLevel(logging.INFO)
logger.propagate = False


class CustomLog:
    def info(self, msg, tag=None):
        if tag:
            logger.info(f"\n[{tag}] {msg}")
        else:
            logger.info(f"\n{msg}")


LOGGER = CustomLog()
