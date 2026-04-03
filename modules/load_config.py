import json
import os

from modules.file_manager import FileAction

config_file_path = "config.json"
runtime_config_file_path = "local_states.json"
runtime_config_defaults = {
    "last_global_sync": 0,
}


def _read_json_file(file_path):
    if not os.path.exists(file_path):
        return {}

    with FileAction(file_path, "r") as file:
        return json.loads(file.read())


def _write_json_file(file_path, data):
    with FileAction(file_path, "w") as file:
        json.dump(data, file, indent=4)


config = _read_json_file(config_file_path)
runtime_config = runtime_config_defaults.copy()
runtime_config.update(_read_json_file(runtime_config_file_path))
config.update(runtime_config)


def save_global_config():
    persistent_config = {
        key: value for key, value in config.items()
        if key not in runtime_config_defaults
    }
    current_runtime_config = {
        key: config.get(key, default_value)
        for key, default_value in runtime_config_defaults.items()
    }

    _write_json_file(config_file_path, persistent_config)
    _write_json_file(runtime_config_file_path, current_runtime_config)


if __name__ == '__main__':
    print(config["current_locale"])
