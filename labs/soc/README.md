# SOC / Wazuh-format alert triage
Offline exercise using synthetic Wazuh JSON records. No Wazuh manager or real endpoint was installed or tested.
`soc_triage` in ../operations.py aggregates authentication failures by source and fixed five-minute UTC buckets; it emits alerts only after five failures. This is not a replacement for Wazuh correlation: a burst across a bucket boundary can be missed, NAT can aggregate users, and an alert requires analyst review.
Run the unit tests. During an actual lab, ingest synthetic events into a disposable manager, compare alert IDs and timestamps, inspect benign login errors, and record false positives. Never use real credentials.


## Real Wazuh runtime test

Run `bash labs/soc/wazuh-smoke.sh` from the repository root with Docker and the official manager image available. The test starts a disposable Wazuh 4.14.11 manager in a network-disabled container, restores image initialization files, validates configuration and feeds a synthetic invalid-user SSH log. It checks both wazuh-logtest rule output and the actual JSON alert generated via the logcollector and analysis engine.

Observed on 2026-11-28: rule 5710, severity level 5; see [runtime-alert.json](runtime-alert.json). Source address is TEST-NET and no real authentication attempt occurred. The container is removed on exit. This is manager-only verification: no Wazuh Indexer, Dashboard, remote agent deployment or real incident response.

Official tool documentation: https://documentation.wazuh.com/current/user-manual/reference/tools/wazuh-logtest.html

Practice: explain the decoder and rule ID, identify a false-positive scenario, and compare the raw log with the generated alert.
