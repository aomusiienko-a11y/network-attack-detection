 FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y \
    suricata \
    tcpdump \
    iproute2 \
    iptables \
    iputils-ping \
    procps \
    python3 \
    python3-requests \
    curl \
    jq \
    && rm -rf /var/lib/apt/lists/*

RUN mkdir -p /logs/pcap \
    /logs/suricata \
    /scripts

WORKDIR /scripts

COPY setup_network.sh .

RUN chmod +x setup_network.sh

CMD ["sleep", "infinity"]
