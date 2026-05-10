from pathlib import Path
import json

def load_config(config_file):
    if config_file.is_file():
        config_required_fields = ["configs", "snapshot_dir", "hash_file", "log_level", "log_file", "webhooks", "http_server"]     
        try:
            with open(config_file, "r", encoding="utf-8") as file:  
                data = json.load(file)
                for required_field in config_required_fields:
                    if required_field not in data:
                        raise KeyError(f"Required field {required_field} does not exists in {config_file}")
                return data
        except PermissionError:
            raise PermissionError("Access denied")
        except json.JSONDecodeError as decodeError:
            raise json.JSONDecodeError(f"Error parsing JSON config: {decodeError.msg} at line {decodeError.lineno}")
    else:
        raise FileNotFoundError(f"File {config_file} not found in path {config_file}")