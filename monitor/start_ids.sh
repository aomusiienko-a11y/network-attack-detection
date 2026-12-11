#!/bin/bash

set -e

mkdir -p /logs/suricata

INTERFACE=$(ip -o -4 addr show | \
    awk '$4 ~ /^172\.30\.10\.20\// {print $2}')

if [ -z "$INTERFACE" ]; then
    echo "Мережевий інтерфейс не знайдено"
    exit 1
fi

echo "Інтерфейс моніторингу: $INTERFACE"

suricata \
    -c /etc/suricata/suricata.yaml \
    -S /lab/local.rules \
    -i "$INTERFACE" \
    -l /logs/suricata
