#!/bin/bash

set -e

FILE="/logs/pcap/traffic.pcap"

if [ ! -f "$FILE" ]; then
    echo "Файл мережевого трафіку не знайдено"
    exit 1
fi

echo "Загальна інформація про пакети"
tcpdump -nn -tttt -r "$FILE"

echo "TCP-пакети"
tcpdump -nn -r "$FILE" tcp

echo "HTTP-трафік"
tcpdump -nn -r "$FILE" 'tcp port 8080'

echo "UDP-пакети"
tcpdump -nn -r "$FILE" udp

echo "ICMP-пакети"
tcpdump -nn -r "$FILE" icmp

echo "Аналіз завершено"
