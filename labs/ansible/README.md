# Ansible localhost automation
No root privileges, remote hosts or cloud infrastructure needed. Optional: install ansible-core in an isolated virtual environment, run ansible-playbook -i localhost, site.yml --check, then run twice without --check. Expect the second real run to report changed=0. The playbook writes only an isolated lab output directory under the current user's home. Validate execution before claiming idempotence.

## Observed execution (2026-11-28)

Ansible Core 2.19.15 in an isolated virtual environment with a temporary HOME: syntax check passed; first run ok=2 changed=2 failed=0; second run ok=2 changed=0 failed=0. Output file contained environment=lab and log_level=info. This verifies idempotence for the local example only.
