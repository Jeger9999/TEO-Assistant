import logging
from teo.config.loader import load_config

def setup_logger():
    config = load_config()
    level_name = config["logging"]["level"].upper()
    level = getattr(logging, level_name, logging.INFO)

    logging.basicConfig(
        level=level,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
    )

    return logging.getLogger("TEO")
