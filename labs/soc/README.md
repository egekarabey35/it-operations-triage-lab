# SOC / Wazuh-format alert triage
Offline exercise using synthetic Wazuh JSON records. No Wazuh manager or real endpoint was installed or tested.
`soc_triage` in ../operations.py aggregates authentication failures by source and fixed five-minute UTC buckets; it emits alerts only after five failures. This is not a replacement for Wazuh correlation: a burst across a bucket boundary can be missed, NAT can aggregate users, and an alert requires analyst review.
Run the unit tests. During an actual lab, ingest synthetic events into a disposable manager, compare alert IDs and timestamps, inspect benign login errors, and record false positives. Never use real credentials.
