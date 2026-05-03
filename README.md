# configwatch

Lightweight config file monitoring tool for Linux. Watches specified files for changes, saves diffs, and sends alerts via email.

## Features

- Monitors any file on the filesystem using inotify
- Detects changes from any editor (vim, nano, echo, etc.)
- Saves unified diffs with timestamps
- Sends email alerts with the diff content
- JSON structured logging
- Runs as a systemd service

## Requirements

- Linux (inotify support required)
- Python 3.10+
- pip packages: `inotify`

## Installation

```bash
git clone https://github.com/yourname/configwatch /opt/configwatch
cd /opt/configwatch
python3 -m venv .venv
source .venv/bin/activate
pip install inotify
```

## Configuration

Copy and edit the example config:

```bash
cp config.json.example /opt/watcher/config.json
```

Edit `/opt/watcher/config.json`:

```json
{
  "configs": [
    "/etc/nginx/nginx.conf",
    "/etc/ssh/sshd_config"
  ],
  "snapshot_dir": "/opt/watcher/snapshots",
  "hash_file": "/opt/watcher/hashes/hashes.json",
  "log_file": "/opt/watcher/logs/configwatch.log",
  "log_level": "INFO",
  "email": {
    "server": "smtp.company.com",
    "port": 587,
    "login": "alerts@company.com",
    "password": "secret",
    "from": "alerts@company.com",
    "to": ["devops@company.com"]
  }
}
```

## Running as systemd service

```bash
cp configwatch.service.example /etc/systemd/system/configwatch.service
# Edit ExecStart path if needed
systemctl daemon-reload
systemctl enable configwatch
systemctl start configwatch
systemctl status configwatch
```

## Logs

```bash
tail -f /opt/watcher/logs/configwatch.log
```

## License

MIT
