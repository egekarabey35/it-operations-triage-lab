import unittest, json
from pathlib import Path
from labs.operations import soc_triage,helpdesk_ticket,metrics,risk_score,monthly_cost,savings
class OperationsTests(unittest.TestCase):
    def event(self, source="192.0.2.4", group="authentication_failed", stamp="2026-01-01T12:01:00Z"):
        return {"timestamp":stamp,"rule":{"groups":[group]},"data":{"srcip":source}}
    def test_soc_threshold(self): self.assertEqual(soc_triage([self.event()]*5)[0]["count"],5)
    def test_soc_below(self): self.assertEqual(soc_triage([self.event()]*4),[])
    def test_soc_benign(self): self.assertEqual(soc_triage([self.event(group="authentication_success")]*10),[])
    def test_soc_sources(self): self.assertEqual(soc_triage([self.event()]*3+[self.event("192.0.2.5")]*3),[])
    def test_soc_window(self): self.assertEqual(soc_triage([self.event()]*3+[self.event(stamp="2026-01-01T12:06:00Z")]*3),[])
    def test_helpdesk_gate(self): self.assertEqual(helpdesk_ticket("labuser","locked")["status"],"identity_verification_required")
    def test_helpdesk_no_mutation(self): self.assertFalse(helpdesk_ticket("labuser","access",True)["changes_performed"])
    def test_helpdesk_invalid(self):
        with self.assertRaises(ValueError): helpdesk_ticket("bad user","locked")
    def test_metrics_format(self): self.assertIn("lab_errors_total 3",metrics(100,3,.12))
    def test_metrics_invalid(self):
        with self.assertRaises(ValueError): metrics(2,3,.1)
    def test_risk_high(self): self.assertEqual(risk_score(3,5,"owner","control")["level"],"high")
    def test_risk_low(self): self.assertEqual(risk_score(1,3,"owner","control")["level"],"low")
    def test_risk_invalid(self):
        with self.assertRaises(ValueError): risk_score(6,3,"owner","control")
    def test_cost_calculation(self):
        p=Path(__file__).resolve().parents[1]/"labs/finops/scenarios.json"
        data=json.loads(p.read_text())
        self.assertEqual(savings(data["baseline"],data["optimized"])["monthly_savings"],"38.10")
    def test_cost_invalid(self):
        with self.assertRaises(ValueError): monthly_cost([{"quantity":-1,"unit_price":1}])

class MonitoringHttpTests(unittest.TestCase):
    def test_scrape(self):
        import threading
        from http.server import HTTPServer
        from urllib.request import urlopen
        from labs.monitoring.exporter import Handler
        server=HTTPServer(("127.0.0.1",0),Handler)
        worker=threading.Thread(target=server.serve_forever,daemon=True)
        worker.start()
        try:
            with urlopen("http://127.0.0.1:%s/metrics"%server.server_port,timeout=2) as response:
                self.assertEqual(response.status,200)
                self.assertIn("lab_requests_total 100",response.read().decode())
        finally:
            server.shutdown()
            server.server_close()
            worker.join()
