import json
import os
import time
import requests
from pathlib import Path

LOKI_URL = os.getenv(
    "LOKI_URL",
    "http://loki:3100/loki/api/v1/push"
)

LOG_FILE = Path("/logs/suricata/eve.json")


def send_event(event):
    alert = event.get("alert", {})

    payload = {
        "streams": [
            {
                "stream": {
                    "job": "suricata",
                    "event_type": "alert",
                    "severity": str(
                        alert.get("severity", 3)
                    ),
                    "action": alert.get(
                        "action", "unknown"
                    )
                },
                "values": [
                    [
                        str(time.time_ns()),
                        json.dumps(
                            event, ensure_ascii=False
                        )
                    ]
                ]
            }
        ]
    }

    response = requests.post(
        LOKI_URL,
        json=payload,
        timeout=10
    )

    response.raise_for_status()


def main():
    if not LOG_FILE.exists():
        raise SystemExit("Журнал Suricata не знайдено")

    count = 0

    with LOG_FILE.open(encoding="utf-8") as file:
        for line in file:
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue

            if event.get("event_type") != "alert":
                continue

            send_event(event)
            count += 1

    print(f"Передано попереджень до Loki: {count}")


if __name__ == "__main__":
    main()
