#!/usr/bin/env bash
set -euo pipefail
# Disposable domain, no host integration; do not reuse demo accounts.
ADMIN_PASS="$(python3 -c 'import secrets; print("A1!"+secrets.token_urlsafe(24))')"
USER_PASS="$(python3 -c 'import secrets; print("A1!"+secrets.token_urlsafe(24))')"
rm -f /etc/samba/smb.conf
samba-tool domain provision --realm=PORTFOLIO.TEST --domain=PORTFOLIO --server-role=dc --dns-backend=SAMBA_INTERNAL --adminpass="$ADMIN_PASS" --use-rfc2307 --option="posix:eadb = /var/lib/samba/private/eadb.tdb" >/tmp/provision.log 2>&1 || { sed -E 's/(password|adminpass).*/[redacted]/Ig' /tmp/provision.log | tail -25; exit 1; }
echo 'PASS: isolated Samba AD domain provisioned'
samba-tool user create labuser "$USER_PASS" >/dev/null
samba-tool group add LabHelpdesk >/dev/null
samba-tool group addmembers LabHelpdesk labuser >/dev/null
samba-tool group listmembers LabHelpdesk | grep -qx labuser
echo 'PASS: user and group membership verified'
samba-tool user disable labuser >/dev/null
python3 - <<'PY'
from samba.samdb import SamDB
from samba.auth import system_session
from samba.param import LoadParm
lp=LoadParm();lp.load_default()
db=SamDB(session_info=system_session(),lp=lp)
def user(): return db.search(expression='(sAMAccountName=labuser)',attrs=['userAccountControl'])[0]
assert int(user()['userAccountControl'][0]) & 2
print('PASS: disabled flag verified in actual AD database')
PY
samba-tool user enable labuser >/dev/null
python3 - <<'PY'
from samba.samdb import SamDB
from samba.auth import system_session
from samba.param import LoadParm
lp=LoadParm();lp.load_default()
db=SamDB(session_info=system_session(),lp=lp)
u=db.search(expression='(sAMAccountName=labuser)',attrs=['userAccountControl'])[0]
assert not (int(u['userAccountControl'][0]) & 2)
print('PASS: account re-enabled and state verified')
PY
samba-tool group removemembers LabHelpdesk labuser >/dev/null
if samba-tool group listmembers LabHelpdesk | grep -qx labuser; then exit 1; fi
echo 'PASS: group access revoked'
samba-tool user delete labuser >/dev/null
samba-tool group delete LabHelpdesk >/dev/null
if samba-tool user list | grep -qx labuser; then exit 1; fi
echo 'PASS: test identity removed'
samba --version
