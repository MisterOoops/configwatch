from pathlib import Path
import shutil
import difflib
from components.logger import logger

def make_snapshot_path(config_path, snapshot_dir):
    snapshot_file_name = str(config_path).replace("/", "_")
    snapshot_dir = Path(snapshot_dir)
    
    return snapshot_dir / snapshot_file_name

def compute_diff(config_path, snapshot_dir):
    config_file = config_path
    snapshot_file = make_snapshot_path(config_path, snapshot_dir)

    if make_snapshot_path(config_path, snapshot_dir).is_file():
        with open(snapshot_file) as snapshot, open(config_file) as config:
            diff = difflib.unified_diff(
                snapshot.readlines(),
                config.readlines(),
                fromfile=str(snapshot_file),
                tofile=str(config_file)
            )

            shutil.copy(config_file, snapshot_file)
            files_diff = list(diff)

            logger.info("".join(files_diff))
            return files_diff
    else:
        shutil.copy(config_file, snapshot_file)
        return None