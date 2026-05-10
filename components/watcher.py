import hashlib
import json
import os
import shutil
from pathlib import Path

import inotify.adapters

from components.config_diff import compute_diff, make_snapshot_path
from components.logger import logger
from components.notifier import send_email
from components.webhooks import send_webhook


def get_files_hash(filepath):
    h = hashlib.sha256()
    with open(filepath, "rb") as file:
        while chunk := file.read(8192):
            h.update(chunk)
    return h.hexdigest()


def load_hashes(hash_file):
    hash_file = Path(hash_file)
    if hash_file.is_file():
        try:
            with open(hash_file, "r", encoding="utf-8") as file:
                data = json.load(file)
                return data
        except PermissionError:
            raise PermissionError("Access denied")
        except json.JSONDecodeError as decodeError:
            raise json.JSONDecodeError(
                f"Error parsing JSON config: {decodeError.msg} at line {decodeError.lineno}"
            )
    else:
        return {}


def save_hash(hashes, hash_file):
    with open(hash_file, "w") as hash_file:
        json.dump(hashes, hash_file)
        hash_file.flush()
        os.fsync(hash_file.fileno())


def watch(config):
    dirs = {}
    for config_dirs in config["configs"]:
        config_path = Path(config_dirs["path"])
        config_dir = config_path.parent
        config_file = config_path.name
        if config_dir not in dirs:
            dirs[config_dir] = [config_file]
        else:
            dirs[config_dir].append(config_file)

    old_hashes = load_hashes(config["hash_file"])
    os.makedirs(config["snapshot_dir"], exist_ok=True)
    os.makedirs(os.path.dirname(config["hash_file"]), exist_ok=True)
    i = inotify.adapters.Inotify()

    for dir in dirs:
        i.add_watch(str(dir))

    for event in i.event_gen(yield_nones=False):
        (_, type_names, path, filename) = event
        if filename in dirs[Path(path)]:
            filepath = Path(path) / filename
            if "IN_CLOSE_WRITE" in type_names:
                actual_config_hash = get_files_hash(filepath)
                old_file_hash = old_hashes.get(str(filepath))

                if old_file_hash != actual_config_hash:
                    # print(f"Old: {old_file_hash}")
                    # print(f"New: {actual_config_hash}")
                    old_hashes[str(filepath)] = actual_config_hash
                    logger.info(f"File {filepath} has changed.")
                    save_hash(old_hashes, config["hash_file"])
                    snapshot_path = make_snapshot_path(filepath, config["snapshot_dir"])
                    configs_diff = compute_diff(filepath, str(config["snapshot_dir"]))
                    if configs_diff is None:
                        snapshot_path = make_snapshot_path(
                            filepath, config["snapshot_dir"]
                        )
                        shutil.copy(filepath, snapshot_path)
                    else:
                        if configs_diff:
                            logger.info(f"Sending email for {filepath}")
                            if config["email"]["enabled"]:
                                send_email(filepath, "".join(configs_diff), config)
                            if config["webhooks"]["enabled"]:
                                send_webhook("".join(configs_diff), config)
