FROM debian:bookworm-slim
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends samba-ad-dc samba-ad-provision samba-common-bin ldb-tools krb5-user python3-samba && rm -rf /var/lib/apt/lists/*
COPY smoke.sh /smoke.sh
ENTRYPOINT ["/bin/bash","/smoke.sh"]
