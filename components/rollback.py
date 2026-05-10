import shutil
import subprocess
from pathlib import Path

from components.config_diff import make_snapshot_path


def rollback(filepath, config):
    for file in config["configs"]:
        if Path(filepath) == Path(file["path"]):
            snapshot_file = make_snapshot_path(Path(filepath), config["snapshot_dir"])
            shutil.copy(snapshot_file, filepath)
            if "rollback_cmd" in file:
                command = file["rollback_cmd"].split(" ")
                subprocess.run(command, check=True)
