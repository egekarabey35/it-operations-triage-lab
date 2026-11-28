#!/usr/bin/env bash
set -euo pipefail
name="portfolio-wazuh-test-$$"
image=wazuh/wazuh-manager:4.14.11
trap 'docker rm -f -v "$name" >/dev/null 2>&1 || true' EXIT
docker run -d --name "$name" --network none --memory 1400m --entrypoint /bin/bash "$image" -c 'sleep infinity' >/dev/null
docker exec "$name" /bin/bash -c 'cp -a /var/ossec/data_tmp/exclusion/var/ossec/etc/. /var/ossec/etc/; cp -an /var/ossec/data_tmp/permanent/var/ossec/. /var/ossec/ 2>/dev/null || true'
docker exec "$name" bash -c 'touch /var/ossec/logs/portfolio-test.log; sed -i "0,/<\/ossec_config>/s|</ossec_config>|<localfile><log_format>syslog</log_format><location>/var/ossec/logs/portfolio-test.log</location></localfile></ossec_config>|" /var/ossec/etc/ossec.conf'
docker exec "$name" /var/ossec/bin/wazuh-analysisd -t
docker exec "$name" /var/ossec/bin/wazuh-control start
docker exec "$name" /var/ossec/bin/wazuh-control status > /tmp/portfolio-wazuh-status.txt || true
grep -q "wazuh-analysisd is running" /tmp/portfolio-wazuh-status.txt
echo "PASS: wazuh-analysisd is running"
printf '%s\n' 'Nov 28 12:00:00 lab sshd[1234]: Failed password for invalid user demo from 192.0.2.4 port 4242 ssh2' | docker exec -i "$name" /var/ossec/bin/wazuh-logtest

# Write a single synthetic test log, not a real authentication attempt.
sleep 3
printf '%s\n' 'Nov 28 12:00:00 lab sshd[1234]: Failed password for invalid user demo from 192.0.2.4 port 4242 ssh2' | docker exec -i "$name" bash -c 'cat >> /var/ossec/logs/portfolio-test.log'
for attempt in $(seq 1 20); do
  if docker exec "$name" bash -c 'grep -F "\"srcip\":\"192.0.2.4\"" /var/ossec/logs/alerts/alerts.json 2>/dev/null | grep -F "\"id\":\"5710\""' >/tmp/portfolio-wazuh-alert.json; then
    echo 'PASS: logcollector -> analysisd -> alerts.json rule 5710'
    exit 0
  fi
  sleep 2
done
echo 'FAIL: live synthetic log did not generate expected alert' >&2
exit 1
