# IT Operations Triage Lab
AI-assisted educational portfolio implementation for junior IT operations and cloud support. Not commercial experience.
Run `python3 -m unittest discover -s tests -v`. Start a loopback test service with `python3 -m http.server 8080 --bind 127.0.0.1`, then run `python3 triage.py http://127.0.0.1:8080/` in a second terminal.
DNS → TCP → HTTP; JSON diagnostics and exit status. Use only authorized systems. DNS resolver timeout is OS-dependent. No paid cloud services needed.

## Additional labs
- [SOC alert triage](labs/soc/README.md): synthetic Wazuh-format events.
- [AD helpdesk workflow](labs/helpdesk/README.md): offline ticket gating and read-only PowerShell example.
- [Monitoring](labs/monitoring/README.md): exporter and local Prometheus/Grafana configuration.
- [Ansible](labs/ansible/README.md): localhost playbook.
- [GRC](labs/grc/README.md): synthetic risk register.
- [FinOps](labs/finops/README.md): hypothetical cost comparison.
These are AI-assisted practice projects. Tests prove only the tested behavior, not professional experience or production deployment. See test-results.txt and each lab's limitations.


## Runtime verification (2026-11-28)

- Monitoring: real Prometheus scrape and Grafana datasource/dashboard integration passed.
- SOC: actual Wazuh manager ingested a synthetic SSH log and wrote rule 5710 to alerts.json.
- Helpdesk: disposable Samba AD database user and group lifecycle checks passed.
- Ansible: real localhost idempotence test passed.

See the linked lab READMEs for reproduction commands and exact limitations. This is AI-assisted portfolio practice; test results do not certify the owner's individual competence or commercial experience.

## Demonstrations and practice

- [Grafana screenshot, short browser recording and runtime evidence](docs/demo/README.md)
- [Technical interview practice exercises](docs/practice-guide.md)
