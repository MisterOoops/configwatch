from components.config import load_config
from components.logger import logs
from components.watcher import watch
from pathlib import Path

config_file = Path("/opt/watcher/config.json")
config_data = load_config(config_file)

logs(config_data)
watch(config_data)