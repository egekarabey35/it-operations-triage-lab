"""Offline portfolio exercises; synthetic data only."""
import json
import re
from collections import defaultdict
from datetime import datetime
from decimal import Decimal

def soc_triage(events, threshold=5):
    """Group Wazuh-format authentication failures by source in 5-minute buckets."""
    grouped = defaultdict(list)
    alerts = []
    for e in events:
        rule = e.get("rule", {})
        src = e.get("data", {}).get("srcip")
        if "authentication_failed" not in rule.get("groups", []) or not src:
            continue
        stamp = datetime.fromisoformat(e["timestamp"].replace("Z", "+00:00"))
        if stamp.tzinfo is None:
            raise ValueError("Timezone required")
        grouped[(src, int(stamp.timestamp()) // 300)].append(e)
    for (src, bucket), rows in sorted(grouped.items()):
        if len(rows) >= threshold:
            alerts.append({"source": src, "window_epoch": bucket*300, "count": len(rows),
                           "severity": "high", "action": "Review authentication logs and verify with account owner"})
    return alerts

def helpdesk_ticket(account, issue, verified=False):
    """Produce a safe approval checklist; does not change directory accounts."""
    if not re.fullmatch(r"[A-Za-z0-9_.-]{1,64}", account):
        raise ValueError("Invalid account")
    actions = {"locked": "Inspect lockout source; unlock only after verification",
               "password": "Use approved password reset process; never record passwords",
               "access": "Check group membership and obtain owner approval"}
    if issue not in actions:
        raise ValueError("Unknown issue")
    return {"account": account, "issue": issue, "status": "review" if verified else "identity_verification_required",
            "next_step": actions[issue], "changes_performed": False}

def metrics(requests, errors, latency_seconds):
    if requests < 0 or errors < 0 or errors > requests or latency_seconds < 0:
        raise ValueError("Invalid counters")
    return f"# TYPE lab_requests_total counter\nlab_requests_total {requests}\n# TYPE lab_errors_total counter\nlab_errors_total {errors}\n# TYPE lab_request_latency_seconds gauge\nlab_request_latency_seconds {latency_seconds}\n"

def risk_score(likelihood, impact, owner, mitigation):
    if not all(type(x) is int and 1 <= x <= 5 for x in (likelihood, impact)):
        raise ValueError("Use integer ratings from 1 to 5")
    if not owner.strip() or not mitigation.strip():
        raise ValueError("Owner and mitigation required")
    score = likelihood * impact
    return {"score": score, "level": "high" if score >= 15 else "medium" if score >= 6 else "low", "owner": owner, "mitigation": mitigation}

def monthly_cost(resources):
    """Decimal-based calculator using supplied hypothetical unit prices."""
    total = Decimal("0")
    for r in resources:
        qty = Decimal(str(r["quantity"]))
        rate = Decimal(str(r["unit_price"]))
        if not qty.is_finite() or not rate.is_finite() or qty < 0 or rate < 0:
            raise ValueError("Prices and quantities must be finite and nonnegative")
        total += qty * rate
    return total.quantize(Decimal(".01"))

def savings(before, after):
    b, a = monthly_cost(before), monthly_cost(after)
    return {"baseline": str(b), "optimized": str(a), "monthly_savings": str(b-a)}
