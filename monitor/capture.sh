#!/bin/bash

set -e

mkdir -p /logs/pcap

echo "Запуск моніторингу мережі"

tcpdump -i any \
    -nn \
    -U \
    -s 0 \
    -w /logs/pcap/traffic.pcap \
    'host 172.30.10.10 and host 172.30.20.30'
