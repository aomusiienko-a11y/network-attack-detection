import json
import time
import argparse
from pathlib import Path
from datetime import datetime, timezone


def process_event(event, output):
    if event.get("event_type") != "alert":
        return

    alert = event.get("alert", {})
    severity = alert.get("severity", 3)

    levels = {
        1: "CRITICAL",
        2: "WARNING",
        3: "INFO"
    }

    level = levels.get(severity, "UNKNOWN")

    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "event_timestamp": event.get("timestamp"),
        "level": level,
        "source_ip": event.get("src_ip"),
        "destination_ip": event.get("dest_ip"),
        "destination_port": event.get("dest_port"),
        "signature": alert.get("signature"),
        "signature_id": alert.get("signature_id"),
        "severity": severity,
        "action": alert.get("action")
    }

    print(
        f"[{level}] "
        f"{record['source_ip']} -> "
        f"{record['destination_ip']} | "
        f"{record['signature']} | "
        f"Action: {record['action']}",
        flush=True
    )

    with output.open("a", encoding="utf-8") as file:
        file.write(json.dumps(record) + "\n")

    if severity == 1:
        print(
            "CRITICAL SECURITY ALERT: "
            "Immediate investigation required!",
            flush=True
        )


def monitor_logs(source, output, duration):
    started = time.monotonic()
    position = 0
    processed = 0

    output.parent.mkdir(parents=True, exist_ok=True)

    print("Real-time security monitoring started", flush=True)

    while duration == 0 or time.monotonic() - started < duration:
        if source.exists():
            if source.stat().st_size < position:
                position = 0

            with source.open("r", encoding="utf-8") as file:
                file.seek(position)

                while True:
                    line = file.readline()

                    if not line:
                        break

                    if not line.endswith("\n"):
                        break

                    position = file.tell()

                    try:
                        event = json.loads(line)

                        if event.get("event_type") == "alert":
                            process_event(event, output)
                            processed += 1

                    except json.JSONDecodeError:
                        continue

        time.sleep(1)

    print(
        f"Monitoring finished. Alerts processed: {processed}",
        flush=True
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--file",
        default="/logs/suricata/eve.json"
    )

    parser.add_argument(
        "--output",
        default="/logs/suricata/realtime-alerts.json"
    )

    parser.add_argument(
        "--duration",
        type=int,
        default=0
    )

    args = parser.parse_args()

    monitor_logs(
        Path(args.file),
        Path(args.output),
        args.duration
    )
