import unittest, socket, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from unittest.mock import Mock
from triage import check_dns,check_tcp,check_http,diagnose,run
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200 if self.path=='/health' else 503); self.end_headers(); self.wfile.write(b'lab')
    def log_message(self,*args): pass
class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server=ThreadingHTTPServer(('127.0.0.1',0),Handler); cls.thread=threading.Thread(target=cls.server.serve_forever,daemon=True); cls.thread.start(); cls.url=f'http://127.0.0.1:{cls.server.server_port}'
    @classmethod
    def tearDownClass(cls): cls.server.shutdown(); cls.server.server_close(); cls.thread.join()
    def test_dns_success(self): self.assertTrue(check_dns('localhost')['ok'])
    def test_dns_failure(self): self.assertFalse(check_dns('example.invalid',Mock(side_effect=socket.gaierror('synthetic failure')))['ok'])
    def test_tcp_success(self): self.assertTrue(check_tcp('127.0.0.1',self.server.server_port)['ok'])
    def test_tcp_failure(self): self.assertFalse(check_tcp('localhost',80,connect=Mock(side_effect=ConnectionRefusedError('simulated refusal')))['ok'])
    def test_http_success(self): self.assertTrue(check_http(self.url+'/health')['ok'])
    def test_http_503(self): self.assertEqual(check_http(self.url+'/broken')['detail'],'HTTP 503')
    def test_health_integration(self): self.assertEqual(run(self.url+'/health')['status'],'healthy')
    def test_degraded_integration(self): self.assertEqual(run(self.url+'/broken')['status'],'degraded')
    def test_reject_invalid_scheme(self):
        with self.assertRaises(ValueError): run('ftp://localhost')
    def test_reject_credentials(self):
        with self.assertRaises(ValueError): run('http://user:pass@localhost')
    def test_priority(self): self.assertIn('resolver',diagnose([{'check':'DNS','ok':False},{'check':'HTTP','ok':False}]))
