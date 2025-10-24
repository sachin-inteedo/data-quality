import logging, yaml

def get_logger(name="ge_framework", config_path="config/logging_config.yml"):
    with open(config_path, "r") as f:
        cfg = yaml.safe_load(f)
    logging.basicConfig(**cfg)
    return logging.getLogger(name)
