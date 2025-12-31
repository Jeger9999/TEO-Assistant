REQUIRED_SECTIONS = ["assistant", "ai", "memory", "logging"]

def validate_config(config: dict):
    for section in REQUIRED_SECTIONS:
        if section not in config:
            raise ValueError(f"Missing config section: {section}")

    if "name" not in config["assistant"]:
        raise ValueError("Missing assistant.name")

    if "model" not in config["ai"]:
        raise ValueError("Missing ai.model")
