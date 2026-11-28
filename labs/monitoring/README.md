# Prometheus / Grafana runtime lab

A synthetic metrics exporter, Prometheus scrape configuration, provisioned Grafana datasource and three-panel dashboard.

## Run locally

From this directory, generate a disposable Grafana password and start the isolated stack:

```bash
export LAB_GRAFANA_PASSWORD="$(python3 -c 'import secrets; print(secrets.token_urlsafe(24))')"
docker compose -p portfolio-monitoring up -d
python3 smoke.py
docker compose -p portfolio-monitoring down -v
unset LAB_GRAFANA_PASSWORD
```

Grafana is at http://127.0.0.1:13000; Prometheus at http://127.0.0.1:19090. Anonymous viewer access is enabled only for this loopback-bound educational deployment. Do not expose it publicly. The smoke test checks a real scrape, error-ratio query, Grafana health, datasource proxy and the dashboard's three panels.

## Observed execution — 2026-11-28

See [runtime-results.txt](runtime-results.txt). All five integration checks passed against actual running services. Containers and lab volumes were removed after the test. The exporter uses synthetic metrics, not production traffic or measured service latency. No production readiness or alert delivery is asserted.

## Practice

Change the synthetic error count, repeat the scrape and explain how the ratio changes. Explain why an unavailable exporter is not equivalent to an application outage.
