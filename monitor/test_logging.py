import json
from datetime import datetime, timezone
from pathlib import Path

event = {
    "timestamp": datetime.now(timezone.utc).isoformat(),
    "event_type": "alert",
    "src_ip": "172.30.10.10",
    "dest_ip": "172.30.20.30",
    "dest_port": 8080,
    "synthetic": True,
    "alert": {
        "signature_id": 9000001,
        "signature": "LAB Test notification",
        "severity": 1,
        "action": "allowed"
    }
}

path = Path("/logs/suricata/test-events.json")

path.parent.mkdir(parents=True, exist_ok=True)

with path.open("w", encoding="utf-8") as file:
    file.write(json.dumps(event) + "\n")

print("Тестове попередження створено")
