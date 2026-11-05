"""One GET of the daemon's FSSC endpoint; no state, query, body or retries.

Reachable means TLS and HTTP succeeded. It does not establish that submission,
queued queries or downloads work. The POSIX deadline includes DNS and headers.
"""
from contextlib import contextmanager
from datetime import datetime, timezone
import math
import signal
import socket
import ssl
import time

import requests

from engine.r5_data import FSSC

EXIT_CODES = {'reachable': 0, 'tls_error': 10, 'dns_failure': 11,
              'timeout': 12, 'http_error': 13, 'other': 14}


@contextmanager
def _deadline(seconds):
    """Bound the whole call, including the resolver (CLI runs on the main thread)."""
    def expired(signum, frame):
        raise TimeoutError('FSSC probe deadline exceeded')
    previous = signal.signal(signal.SIGALRM, expired)
    start = time.monotonic()
    timer = signal.setitimer(signal.ITIMER_REAL, seconds)
    try:
        yield
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, previous)
        if timer[0]:
            signal.setitimer(signal.ITIMER_REAL,
                             max(.000001, timer[0] - (time.monotonic() - start)), timer[1])


def _causes(exc):
    """Requests/urllib3 nest DNS and TLS errors inside reason and args."""
    pending, seen = [exc], set()
    while pending:
        item = pending.pop()
        if not isinstance(item, BaseException) or id(item) in seen:
            continue
        seen.add(id(item))
        yield item
        pending.extend((item.__cause__, item.__context__, getattr(item, 'reason', None)))
        pending.extend(item.args)


def probe(timeout=10.):
    """Return (one JSON-ready record, exit code); never resolve the data root."""
    record = dict(time=datetime.now(timezone.utc).isoformat(), endpoint=None,
                  outcome='other', detail='')
    try:
        if not math.isfinite(timeout) or not 0 < timeout <= 60:
            raise ValueError('timeout must be finite and in (0, 60] seconds')
        with _deadline(timeout):
            client = FSSC()
            with client.session as session:
                record['endpoint'] = client.query_endpoint()
                request = session.prepare_request(requests.Request('GET', record['endpoint']))
                # Match Session.request's TLS/CA/proxy/environment merge, then
                # use its adapter directly. Even with allow_redirects=False,
                # Session.send builds Response.next and reads redirect bodies.
                settings = session.merge_environment_settings(request.url, {}, True, None, None)
                adapter = session.get_adapter(request.url)
                with adapter.send(request, timeout=timeout, **settings) as response:
                    code = response.status_code
                    record['outcome'] = 'reachable' if 200 <= code < 300 else 'http_error'
                    record['detail'] = f'HTTP {code}; response body not read'
    except Exception as exc:
        causes = list(_causes(exc))
        if any(isinstance(e, (requests.exceptions.SSLError, ssl.SSLError)) for e in causes):
            record['outcome'] = 'tls_error'
            record['detail'] = 'TLS handshake or certificate verification failed'
            if any(isinstance(e, ssl.SSLCertVerificationError) and
                   getattr(e, 'verify_code', None) in (62, 64) for e in causes):
                record['detail'] = 'TLS certificate hostname/IP mismatch'
        elif any(isinstance(e, socket.gaierror) for e in causes):
            record['outcome'] = 'dns_failure'
            record['detail'] = 'DNS resolution failed'
        elif any(isinstance(e, (requests.Timeout, TimeoutError)) for e in causes):
            record['outcome'] = 'timeout'
            record['detail'] = 'Connection, headers or whole-call deadline exceeded'
        else:
            # Exception strings can contain proxy credentials; report type only.
            record['detail'] = type(exc).__name__
    return record, EXIT_CODES[record['outcome']]
