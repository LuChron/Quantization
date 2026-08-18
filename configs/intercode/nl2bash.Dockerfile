FROM ubuntu:22.04

ARG DEBIAN_FRONTEND=noninteractive

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        bash \
        bsdmainutils \
        coreutils \
        cpio \
        cron \
        curl \
        dnsutils \
        git \
        imagemagick \
        iputils-ping \
        jq \
        net-tools \
        psmisc \
        python3 \
        tree \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

ARG FILE_SYSTEM_VERSION=1
COPY docker/bash_scripts/setup_nl2b_fs_${FILE_SYSTEM_VERSION}.sh /setup_nl2b_fs.sh
RUN chmod +x /setup_nl2b_fs.sh && /setup_nl2b_fs.sh

COPY docker/docker.gitignore /.gitignore
RUN git config --global user.email "intercode@pnlp.org" \
    && git config --global user.name "intercode" \
    && git init \
    && git add -A \
    && git commit -m "initial commit"

WORKDIR /
