from pathlib import Path
import yaml

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CONFIG_FILE = PROJECT_ROOT / "config" / "config.yaml"


def load_config():
    """Load framework settings from config/config.yaml."""
    with CONFIG_FILE.open("r", encoding="utf-8") as file:
        return yaml.safe_load(file)


CONFIG = load_config()
BASE_URL = CONFIG["base_url"].rstrip("/")
TIMEOUT = int(CONFIG.get("timeout", 30))
HEADERS = CONFIG.get("headers", {})
ENVIRONMENT = CONFIG.get("environment", "qa")
