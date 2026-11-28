# Verified lab demo

Captured from the running local Docker stack, 2026-11-28.

![Live Grafana lab dashboard](grafana-dashboard.png)

[Download the 8-second browser recording](grafana-demo.mp4) · [Runtime check output](monitoring-demo.txt)

Three panels show exporter availability, synthetic error ratio (3%) and synthetic latency. The short time range contains only newly scraped lab data. Values are synthetic; the Grafana and Prometheus integration is real. This is not a production monitoring benchmark.

Additional runtime evidence:
- [Wazuh actual generated alert](../../labs/soc/runtime-alert.json)
- [Samba AD directory lifecycle](../../labs/helpdesk/samba/runtime-results.txt)
- [Ansible two-run idempotence](../../labs/ansible/README.md)

All recording was made in an isolated browser profile connected to loopback services. No personal accounts, passwords or real traffic are included. Containers were removed after recording.
