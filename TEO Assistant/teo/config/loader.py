import json
from teo.config.schema import validate_config

_config_cache = None

def load_config(path="config.json") -> dict:
    global _config_cache

    if _config_cache is None:
        with open(path, "r", encoding="utf-8") as f:
            config = json.load(f)
        validate_config(config)
        _config_cache = config

    return _config_cache
