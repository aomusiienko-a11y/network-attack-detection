import json
import argparse
import time
from collections import Counter
from pathlib import Path


def analyze(filename, follow=False):
    counts = Counter()
    sources = Counter()

    path = Path(filename)

    if not path.exists():
        print("Файл журналу не знайдено")
        return

    with path.open(encoding="utf-8") as file:
        while True:
            line = file.readline()

            if not line:
                if follow:
                    time.sleep(1)
                    continue
                break

            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue

            if event.get("event_type") != "alert":
                continue

            alert = event.get("alert", {})
            severity = alert.get("severity", 3)
            signature = alert.get("signature", "Unknown")
            source = event.get("src_ip", "Unknown")
            destination = event.get("dest_ip", "Unknown")
            action = alert.get("action", "Unknown")

            counts[signature] += 1
            sources[source] += 1

            if severity <= 2:
                print(
                    f"[ПРІОРИТЕТ {severity}] "
                    f"{event.get('timestamp')} | "
                    f"{source} -> {destination} | "
                    f"{signature} | {action}",
                    flush=True
                )

    print("\nСтатистика попереджень:")

    for name, count in counts.most_common():
        print(f"{name}: {count}")

    print("\nIP-адреси джерел:")

    for source, count in sources.most_common():
        print(f"{source}: {count}")

    print(f"\nУсього попереджень: {sum(counts.values())}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--file",
        default="/logs/suricata/eve.json"
    )

    parser.add_argument(
        "--follow",
        action="store_true"
    )

    args = parser.parse_args()

    analyze(args.file, args.follow)
