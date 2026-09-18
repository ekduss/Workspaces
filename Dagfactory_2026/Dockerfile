FROM apache/airflow:3.2.1-python3.12

USER root

ENV DEBIAN_FRONTEND=noninteractive

RUN set -eux;\
    dpkg --add-architecture i386; \
    apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    g++ \
    build-essential \
    libffi-dev \
    libssl-dev \
    python3-dev \
    file \
    make \
    nano \
    gcc-multilib \
    g++-multilib \
    libc6-dev-i386 \
    libc6:i386 libstdc++6:i386 libncurses5:i386 \
 && apt-get clean \
 && rm -rf /var/lib/apt/lists/*

RUN mkdir -p /home/airflow/.ssh && \
    touch /home/airflow/.ssh/known_hosts && \
    chown -R airflow:root /home/airflow/.ssh && \
    chmod 700 /home/airflow/.ssh && \
    chmod 600 /home/airflow/.ssh/known_hosts

USER airflow
RUN pip install --upgrade pip

COPY requirements.txt /
RUN pip install --no-cache-dir -r /requirements.txt
