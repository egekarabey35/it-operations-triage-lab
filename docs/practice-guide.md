# Technical interview practice

These are practice prompts for the portfolio owner, not completed assessments. Reproduce each exercise personally before claiming proficiency.

| Area | Question | Answer checkpoints | Practical task |
|---|---|---|---|
| IT support | A hostname resolves but HTTP fails. Where do you look? | TCP reachability, port, TLS, HTTP status and service logs; DNS success does not prove service health. | Run triage against a local healthy HTTP endpoint, then stop it and compare the output. |
| Networking | DNS versus TCP versus HTTP? | Name resolution, transport connection, application protocol. | Explain the failure classification in triage.py without reading notes. |
| SOC | What does Wazuh rule 5710 demonstrate? | Nonexistent SSH user; rule level 5; inspect source and context; synthetic event, not proof of compromise. | Re-run the disposable Wazuh test, inspect the resulting JSON and identify rule, source and location. |
| SOC | What can cause false positives? | Mistyped usernames, service accounts, NAT aggregation; correlate with known context. | Change the synthetic Python alert sequence and explain the threshold and window limits. |
| Directory | Disable versus lockout? | Disable is administrative; lockout typically follows policy and failed authentication. | Reproduce the Samba user/group test and explain the account-control flag. |
| Directory | Why verify identity before resetting passwords? | Prevent unauthorized recovery; follow approval process and record the ticket. | Write a mock ticket with no passwords or real identities. |
| Monitoring | What does up=1 mean? | Scrape success, not end-to-end service health. | Stop only the isolated exporter and check up; restore and recheck. |
| Monitoring | What does 3% synthetic error ratio mean? | 3 errors out of 100 requests; cumulative counters are not a rolling rate. | Explain rate() versus raw counters; modify lab fixtures and validate the query. |
| Ansible | Why run a playbook twice? | Check idempotence; desired state should yield changed=0 on the second run. | Use the documented isolated lab, run twice and explain recap. |
| AWS | Why private subnets and ALB? | Restrict direct ingress; separate public load balancer and private workload; egress still needs routing. | Trace the Terraform VPC design. Do not run apply or incur charges. |
| Kubernetes | Why is static NetworkPolicy validation insufficient? | CNI enforcement and additive policies matter; schema validity does not prove isolation. | Explain the Kind smoke test and what it does not verify. |
| Webhooks | Why HMAC and duplicate suppression? | Authenticate exact raw body; reduce replay; finite TTL is not permanent ledger idempotence. | Read tests and explain what happens with invalid signature or Redis failure. |
| Compliance | What if scanner evidence is missing? | Fail closed rather than assume a pass; distinguish scan failure from no findings. | Run the audit generator unit tests and identify the negative fixture. |
| FinOps | What does the scenario omit? | Real prices, usage, taxes, traffic and performance constraints. | Change the local JSON quantities and explain the resulting savings. |

## Interview introduction
State your associate degree, target junior role and verified training. Describe the portfolio as AI-assisted educational labs. Discuss only tasks you personally reproduced and understood; do not call them professional production experience. Use the project README and test evidence to demonstrate scope, and state limitations directly.
