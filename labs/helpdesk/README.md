# Active Directory helpdesk workflow
Offline identity-verification and ticket-routing exercise. Run the Python tests for account validation and approval gating. The PowerShell example is a read-only query intended for an authorized disposable Windows domain lab with RSAT. It is not tested on this Linux host; no domain was created and no accounts were modified.
For a full lab, create test identities, reproduce lockout, inspect group membership, obtain documented approval and verify account recovery. Never collect passwords in a ticket.


## Real directory database lab (Samba AD)

Build and run an isolated disposable Samba AD domain:

```bash
docker build -t portfolio-samba-ad:test labs/helpdesk/samba
docker run --rm --network none --memory 768m --hostname dc1 portfolio-samba-ad:test
```

The script generates random temporary credentials, provisions a Samba AD domain, creates a user and group, grants and removes membership, disables and re-enables the user (checking actual userAccountControl flags), and deletes the test objects. No passwords are committed. The isolated container uses a local TDB extended-attribute backend for provisioning without privileged Docker capabilities; do not deploy this configuration in production.

Observed on 2026-11-28: all six checks passed using Samba 4.17.12-Debian. See [samba/runtime-results.txt](samba/runtime-results.txt). This is a real Samba directory database, not Microsoft Windows Server. No domain-joined Windows workstation, RSAT, LDAP network authentication, GPO enforcement or actual account lockout was tested.

Practice: explain the difference between disabling a user and a lockout; explain why account verification and access approvals are required before helpdesk actions.

Reference: https://www.samba.org/samba/docs/current/man-html/samba-tool.8.html
