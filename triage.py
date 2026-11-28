"""Read-only diagnostic checks for authorized systems."""
import argparse, json, socket, time
from urllib.request import urlopen
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit

def check_dns(host, resolve=socket.getaddrinfo):
    try:
        ips=sorted({a[4][0] for a in resolve(host,None)})
        return {'check':'DNS','ok':bool(ips),'detail':', '.join(ips)}
    except OSError as e: return {'check':'DNS','ok':False,'detail':str(e)}

def check_tcp(host,port,timeout=3,connect=socket.create_connection):
    try:
        with connect((host,port),timeout): pass
        return {'check':'TCP','ok':True,'detail':f'{host}:{port} reachable'}
    except OSError as e: return {'check':'TCP','ok':False,'detail':str(e)}

def check_http(url,timeout=3,opener=urlopen):
    start=time.monotonic()
    try:
        with opener(url,timeout=timeout) as r: status=r.status
        return {'check':'HTTP','ok':200<=status<400,'detail':f'HTTP {status}','latency_ms':round((time.monotonic()-start)*1000,1)}
    except HTTPError as e: return {'check':'HTTP','ok':False,'detail':f'HTTP {e.code}'}
    except (URLError,OSError) as e: return {'check':'HTTP','ok':False,'detail':str(e)}

def diagnose(results):
    for r in results:
        if not r['ok']:
            return {'DNS':'Investigate resolver, DNS records and hostname.','TCP':'Check service listener, routing and firewall.','HTTP':'Inspect application logs, endpoint and HTTP status.'}[r['check']]
    return 'All checks passed; investigate intermittent or client-specific symptoms if needed.'

def run(url,timeout=3):
    p=urlsplit(url)
    if p.scheme not in ('http','https') or not p.hostname or p.username or p.password: raise ValueError('Use a plain HTTP(S) URL without credentials')
    host=p.hostname; port=p.port or (443 if p.scheme=='https' else 80)
    results=[check_dns(host),check_tcp(host,port,timeout),check_http(url,timeout)]
    return {'target':url,'checks':results,'next_action':diagnose(results),'status':'healthy' if all(r['ok'] for r in results) else 'degraded'}

def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('url'); ap.add_argument('--timeout',type=float,default=3); args=ap.parse_args()
    if not 0<args.timeout<=30: ap.error('timeout must be within 0–30 seconds')
    try: result=run(args.url,args.timeout)
    except ValueError as e: ap.error(str(e))
    print(json.dumps(result,indent=2)); return 0 if result['status']=='healthy' else 1
if __name__=='__main__': raise SystemExit(main())
