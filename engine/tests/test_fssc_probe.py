"""Round-12 probe: real local TLS, one GET, bounded time and no pipeline I/O."""
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import ipaddress
import json
import signal
import socket
import ssl
import threading
import time

import pytest
import requests
import urllib3.response
from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.x509.oid import NameOID

from engine import fssc_probe, rubinlat_orcus
from engine.r5_data import FSSC

# Captured before conftest's HTTP guard; restored only behind a loopback check.
_REQUEST = requests.sessions.Session.request
_SEND = requests.adapters.HTTPAdapter.send


@pytest.fixture
def probe_io(monkeypatch, tmp_path):
    calls = []
    def local_send(self, request, **kwargs):
        assert request.method == 'GET' and request.url.startswith('https://127.0.0.1:')
        assert kwargs['stream'] is True and kwargs['verify'] is not False
        calls.append((request.method, request.url, kwargs))
        return _SEND(self, request, **kwargs)
    # Guard the transport boundary, including the direct-adapter probe. Allow
    # Session.request here so these tests also exercise the Round-12 baseline.
    monkeypatch.setattr(requests.sessions.Session, 'request', _REQUEST)
    monkeypatch.setattr(requests.adapters.HTTPAdapter, 'send', local_send)
    monkeypatch.setenv('NO_PROXY', '127.0.0.1')
    def forbidden(*args, **kwargs):
        raise AssertionError('Probe must not access pipeline state or start work')
    monkeypatch.setattr(rubinlat_orcus.config, 'data_root', forbidden)
    monkeypatch.setattr(rubinlat_orcus, 'Ledger', forbidden)
    monkeypatch.setattr(FSSC, 'submit', forbidden)
    monkeypatch.setattr(FSSC, 'get', forbidden)
    import sqlite3
    monkeypatch.setattr(sqlite3, 'connect', forbidden)
    return calls


@pytest.fixture(scope='module')
def probe_certificates(tmp_path_factory):
    root = tmp_path_factory.mktemp('probe_certs')
    now = datetime.now(timezone.utc)
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    ca_name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, 'Round12 local test CA')])
    def builder(subject, public_key):
        return (x509.CertificateBuilder().subject_name(subject).issuer_name(ca_name)
                .public_key(public_key).serial_number(x509.random_serial_number())
                .not_valid_before(now - timedelta(days=1)).not_valid_after(now + timedelta(days=1)))
    ca = builder(ca_name, key.public_key()).add_extension(
        x509.BasicConstraints(ca=True, path_length=None), critical=True).sign(key, hashes.SHA256())
    ca_path = root / 'ca.pem'
    ca_path.write_bytes(ca.public_bytes(serialization.Encoding.PEM))
    paths = {}
    for valid in (True, False):
        server_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        name = '127.0.0.1' if valid else 'wrong-subject.invalid'
        subject = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, name)])
        san = x509.IPAddress(ipaddress.ip_address(name)) if valid else x509.DNSName(name)
        cert = builder(subject, server_key.public_key()).add_extension(
            x509.SubjectAlternativeName([san]), critical=False).sign(key, hashes.SHA256())
        cert_path, key_path = root / f'{valid}.pem', root / f'{valid}.key'
        cert_path.write_bytes(cert.public_bytes(serialization.Encoding.PEM))
        key_path.write_bytes(server_key.private_bytes(serialization.Encoding.PEM,
                            serialization.PrivateFormat.PKCS8, serialization.NoEncryption()))
        paths[valid] = (cert_path, key_path)
    return ca_path, paths


@contextmanager
def stub(certificates, *, valid=True, status=200, delay=0., trickle=False,
         body=None, stall_body=False):
    seen = []
    release = threading.Event()
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args): pass
        def do_GET(self):
            seen.append((self.command, self.path))
            try:
                if trickle:
                    self.wfile.write(b'HTTP/1.1 200 OK\r\n')
                    for _ in range(20):
                        self.wfile.write(b'X-Progress: yes\r\n')
                        self.wfile.flush()
                        time.sleep(.02)
                time.sleep(delay)
                self.send_response(status)
                self.send_header('Location', 'http://other.invalid/do-not-follow')
                self.send_header('Content-Length', str(len(body) if body is not None else 1000000))
                self.end_headers()
                self.wfile.flush()
                if stall_body:
                    # Keep the connection open indefinitely, until test cleanup.
                    # Merely closing without a body does not expose R12V-1.
                    release.wait()
                elif body is not None:
                    self.wfile.write(body)
                    self.wfile.flush()
            except (BrokenPipeError, ConnectionResetError, ssl.SSLError):
                pass
    server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(*certificates[1][valid])
    server.socket = context.wrap_socket(server.socket, server_side=True)
    thread = threading.Thread(target=server.serve_forever, kwargs={'poll_interval': .01}, daemon=True)
    thread.start()
    try:
        yield f'https://127.0.0.1:{server.server_port}/query', seen
    finally:
        release.set()
        server.shutdown()
        server.server_close()
        thread.join(timeout=2)


@pytest.mark.parametrize('valid,status,delay,expected', [
    (True, 200, 0., 'reachable'), (False, 200, 0., 'tls_error'),
    (True, 503, 0., 'http_error'), (True, 302, 0., 'http_error'),
    (True, 200, .4, 'timeout'),
])
def test_probe_local_tls_and_http(monkeypatch, probe_io, probe_certificates, capsys,
                                  valid, status, delay, expected):
    monkeypatch.setenv('REQUESTS_CA_BUNDLE', str(probe_certificates[0]))
    with stub(probe_certificates, valid=valid, status=status, delay=delay) as (url, seen):
        monkeypatch.setattr(FSSC, 'query_endpoint', staticmethod(lambda: url))
        start = time.monotonic()
        code = rubinlat_orcus.main(['fssc-probe', '--timeout', '.15'])
        elapsed = time.monotonic() - start
        output = capsys.readouterr()
        assert not output.err and len(output.out.splitlines()) == 1
        record = json.loads(output.out)
        assert set(record) == {'time', 'endpoint', 'outcome', 'detail'}
        assert datetime.fromisoformat(record['time']).utcoffset() == timedelta(0)
        assert record['endpoint'] == url and record['outcome'] == expected
        assert code == fssc_probe.EXIT_CODES[expected]
        assert len(probe_io) == 1 and elapsed < .8
        assert seen == ([('GET', '/query')] if valid else [])
        if not valid:
            assert record['detail'] == 'TLS certificate hostname/IP mismatch'


def test_probe_total_deadline_includes_trickling_headers(monkeypatch, probe_io, probe_certificates):
    monkeypatch.setenv('REQUESTS_CA_BUNDLE', str(probe_certificates[0]))
    with stub(probe_certificates, trickle=True) as (url, seen):
        monkeypatch.setattr(FSSC, 'query_endpoint', staticmethod(lambda: url))
        start = time.monotonic()
        record, code = fssc_probe.probe(.12)
        assert code == 12 and record['outcome'] == 'timeout'
        assert time.monotonic() - start < .35
        assert len(probe_io) == 1 and seen == [('GET', '/query')]


@pytest.mark.parametrize('error,expected', [(socket.gaierror(-2, 'stub'), 'dns_failure'),
                                          (TimeoutError('stub'), 'timeout')])
def test_probe_resolver_errors(monkeypatch, probe_io, probe_certificates, error, expected):
    monkeypatch.setattr(FSSC, 'query_endpoint', staticmethod(lambda: 'https://127.0.0.1:1/query'))
    def fail(*args, **kwargs): raise error
    monkeypatch.setattr(socket, 'getaddrinfo', fail)
    record, code = fssc_probe.probe(.2)
    assert code == fssc_probe.EXIT_CODES[expected] and record['outcome'] == expected
    assert len(probe_io) == 1


def test_probe_other_invalid_ca_configuration(monkeypatch, probe_io, probe_certificates, tmp_path):
    monkeypatch.setenv('REQUESTS_CA_BUNDLE', str(tmp_path / 'missing-ca.pem'))
    with stub(probe_certificates) as (url, seen):
        monkeypatch.setattr(FSSC, 'query_endpoint', staticmethod(lambda: url))
        record, code = fssc_probe.probe(.2)
    assert code == 14 and record['outcome'] == 'other' and len(probe_io) == 1
    assert seen == []


@pytest.mark.parametrize('timeout', [0., -1., float('nan'), float('inf'), 61.])
def test_probe_invalid_timeout_makes_no_request(probe_io, timeout):
    record, code = fssc_probe.probe(timeout)
    assert code == 14 and record['outcome'] == 'other' and probe_io == []


def test_probe_reuses_daemon_endpoint_and_ca(monkeypatch, probe_io):
    from astroquery.fermi import FermiLATClass
    configured = FermiLATClass.request_url
    assert FSSC.query_endpoint() == configured
    monkeypatch.setenv('REQUESTS_CA_BUNDLE', '/local-stub/ca.pem')
    calls = []
    def send(adapter, request, **kwargs):
        assert request.url == configured and request.method == 'GET'
        assert kwargs['stream'] is True and kwargs['verify'] == '/local-stub/ca.pem'
        calls.append(request.url)
        response = requests.Response()
        response.status_code = 200
        response._content_consumed = True
        return response
    monkeypatch.setattr(requests.adapters.HTTPAdapter, 'send', send)
    record, code = fssc_probe.probe()
    assert code == 0 and record['endpoint'] == configured and calls == [configured]


@pytest.mark.parametrize('endpoint', ['http://fermi.gsfc.nasa.gov/query',
                                     'https://other.invalid/query'])
def test_probe_rejects_unsafe_endpoint(monkeypatch, probe_io, endpoint):
    from astroquery.fermi import FermiLATClass
    monkeypatch.setattr(FermiLATClass, 'request_url', endpoint)
    record, code = fssc_probe.probe()
    assert code == 14 and record['outcome'] == 'other' and probe_io == []


@pytest.mark.parametrize('status', [200, 503, 301, 302, 303, 307, 308])
@pytest.mark.parametrize('stalled', [False, True], ids=['finite', 'stalled'])
def test_R12V_1_no_response_body(monkeypatch, probe_io, probe_certificates, capsys,
                                status, stalled):
    """Real TLS server; redirect bodies must never be read, waited for or followed."""
    monkeypatch.setenv('REQUESTS_CA_BUNDLE', str(probe_certificates[0]))
    reads = []
    original_read = urllib3.response.HTTPResponse.read
    def read(response, *args, **kwargs):
        reads.append(True)
        return original_read(response, *args, **kwargs)
    monkeypatch.setattr(urllib3.response.HTTPResponse, 'read', read)
    alarms = []
    def prior_handler(*args):
        alarms.append(args)
    old_handler = signal.signal(signal.SIGALRM, prior_handler)
    old_timer = signal.setitimer(signal.ITIMER_REAL, 5., .75)
    start = time.monotonic()
    try:
        with stub(probe_certificates, status=status, body=b'body forbidden\n'*4096,
                  stall_body=stalled) as (url, seen):
            monkeypatch.setattr(FSSC, 'query_endpoint', staticmethod(lambda: url))
            begin = time.monotonic()
            code = rubinlat_orcus.main(['fssc-probe', '--timeout', '1.2'])
            elapsed = time.monotonic()-begin
            output = capsys.readouterr()
            timer = signal.getitimer(signal.ITIMER_REAL)
            assert signal.getsignal(signal.SIGALRM) is prior_handler
            assert timer[1] == .75 and abs(timer[0]-(5.-(time.monotonic()-start))) < .1
            assert not alarms
            assert reads == [], 'Response body read attempted'
            assert elapsed < .6, 'Probe waited for body rather than returning after headers'
            assert code == (0 if status==200 else 13)
            assert seen == [('GET', '/query')] and len(probe_io)==1
            assert not output.err and len(output.out.splitlines())==1
            record = json.loads(output.out)
            assert set(record)=={'time','endpoint','outcome','detail'}
            assert record['detail']==f'HTTP {status}; response body not read'
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, old_handler)
        if old_timer[0]:
            signal.setitimer(signal.ITIMER_REAL,
                             max(.000001, old_timer[0]-(time.monotonic()-start)), old_timer[1])


@pytest.mark.parametrize('trust_env,request_ca,curl_ca', [
    (True, 'request-ca.pem', 'curl-ca.pem'), (True, None, 'curl-ca.pem'),
    (True, None, None), (False, 'request-ca.pem', 'curl-ca.pem'),
])
def test_R12V_1_daemon_transport_settings(monkeypatch, trust_env, request_ca, curl_ca):
    """Compare actual adapter arguments with the daemon's ordinary Session path."""
    url = 'https://127.0.0.1:1234/query'
    monkeypatch.setattr(FSSC, 'query_endpoint', staticmethod(lambda: url))
    for key in ('http_proxy','https_proxy','all_proxy','no_proxy',
                'HTTP_PROXY','HTTPS_PROXY','ALL_PROXY','NO_PROXY',
                'REQUESTS_CA_BUNDLE','CURL_CA_BUNDLE'):
        monkeypatch.delenv(key, raising=False)
    monkeypatch.setenv('HTTPS_PROXY', 'http://127.0.0.1:1235')
    if request_ca:
        monkeypatch.setenv('REQUESTS_CA_BUNDLE', request_ca)
    if curl_ca:
        monkeypatch.setenv('CURL_CA_BUNDLE', curl_ca)
    session = requests.Session()
    session.trust_env = trust_env
    session.verify = 'session-ca.pem'
    session.cert = ('client-cert.pem', 'client-key.pem')
    session.proxies = {'http': 'http://127.0.0.1:1236'}
    session.headers['X-Session'] = 'same-preparation'
    client = FSSC(session=session)
    monkeypatch.setattr(fssc_probe, 'FSSC', lambda: client)
    observed = []
    def send(adapter, request, **kwargs):
        observed.append((request.method, request.url, dict(request.headers), kwargs))
        response = requests.Response()
        response.status_code = 200
        response._content_consumed = True
        return response
    monkeypatch.setattr(requests.adapters.HTTPAdapter, 'send', send)
    _REQUEST(session, 'GET', url, timeout=.9, stream=True, allow_redirects=False).close()
    record, code = fssc_probe.probe(.9)
    assert code==0 and record['outcome']=='reachable'
    assert len(observed)==2 and observed[0]==observed[1]
    settings = observed[1][-1]
    assert settings['verify']==((request_ca or curl_ca or 'session-ca.pem') if trust_env else 'session-ca.pem')
    assert settings['cert']==session.cert and settings['stream'] is True
    assert settings['proxies'].get('https')==('http://127.0.0.1:1235' if trust_env else None)
