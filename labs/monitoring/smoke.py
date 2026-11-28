import json,time
from urllib.request import urlopen
from urllib.parse import urlencode

def get(url):
    with urlopen(url,timeout=5) as r:return json.load(r)
def wait_for(fn):
    last=None
    for _ in range(45):
        try: return fn()
        except Exception as e:last=e;time.sleep(2)
    raise RuntimeError(str(last))
def query(base,expr,expected):
    result=get(base+"?"+urlencode({"query":expr}))["data"]["result"]
    assert len(result)==1 and abs(float(result[0]["value"][1])-expected)<1e-6,result
    return float(result[0]["value"][1])
prom="http://127.0.0.1:19090/api/v1/query"
graf="http://127.0.0.1:13000/api/datasources/proxy/uid/lab-prom/api/v1/query"
print("Prometheus exporter up:",wait_for(lambda:query(prom,'up{job="lab-exporter"}',1)))
print("Prometheus error ratio:",query(prom,"lab_errors_total / lab_requests_total",.03))
print("Grafana database:",wait_for(lambda:get("http://127.0.0.1:13000/api/health"))["database"])
print("Grafana proxied Prometheus query:",wait_for(lambda:query(graf,"lab_requests_total",100)))
dash=wait_for(lambda:get("http://127.0.0.1:13000/api/dashboards/uid/ops-lab"))
assert len(dash["dashboard"]["panels"])==3
print("Provisioned dashboard panels:",len(dash["dashboard"]["panels"]))
