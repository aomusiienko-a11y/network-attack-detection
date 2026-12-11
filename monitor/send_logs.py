import json
import os
import time
import argparse
import requests
from pathlib import Path

LOKI_URL = os.getenv(
    "LOKI_URL",
    "http://loki:3100/loki/api/v1/push"
)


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
                    ),
                    "synthetic": str(
                        event.get("synthetic", False)
                    ).lower()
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
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--file",
        default="/logs/suricata/eve.json"
    )

    args = parser.parse_args()
    path = Path(args.file)

    if not path.exists():
        raise SystemExit("Журнал не знайдено")

    count = 0

    with path.open(encoding="utf-8") as file:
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
