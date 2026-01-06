import json
from datetime import datetime
from typing import List, Dict

LOG_FILE = "devops_actions.log"


def log_action(
    service_name: str,
    environment: str,
    action: str,
    status: str,
    message: str,
) -> None:
    """Append a single log entry to a local file."""
    entry = {
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "service_name": service_name,
        "environment": environment,
        "action": action,
        "status": status,
        "message": message,
    }
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")


def read_logs(limit: int = 20) -> List[Dict]:
    """Read the last `limit` log entries from the file."""
    try:
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except FileNotFoundError:
        return []

    # take last `limit` lines
    last_lines = lines[-limit:]
    entries = []
    for line in last_lines:
        try:
            entries.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    # newest first
    return list(reversed(entries))
