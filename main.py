import threading
from pathlib import Path

from components.config import load_config
from components.logger import logs
from components.watcher import watch
from components.web_server import start_web_server

config_file = Path("/opt/watcher/config.json")
config_data = load_config(config_file)

logs(config_data)

t = threading.Thread(target=start_web_server, args=(config_data,))
t.start()

watch(config_data)
