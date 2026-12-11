#!/bin/bash

set -e

echo "Налаштування маршрутизації"

sysctl -w net.ipv4.ip_forward=1

iptables -F FORWARD
iptables -P FORWARD DROP

iptables -A FORWARD \
    -m conntrack \
    --ctstate ESTABLISHED,RELATED \
    -j ACCEPT

iptables -A FORWARD \
    -s 172.30.10.10 \
    -d 172.30.20.30 \
    -p tcp --dport 8080 \
    -j ACCEPT

echo "Правила маршрутизації:"
ip route show

echo "Правила фільтрації:"
iptables -L FORWARD -n -v

echo "Налаштування завершено"
