import io
import unittest
from email.message import Message
from unittest.mock import patch
from urllib.error import HTTPError

import assets


class HttpPacingTests(unittest.TestCase):
    def setUp(self):
        self.now = 100.0
        self.starts = []
        self.delays = []
        self.patches = [
            patch.object(assets, '_last_tonapi_request', None),
            patch.object(assets.time, 'monotonic', side_effect=lambda: self.now),
            patch.object(assets.time, 'sleep', side_effect=self.sleep),
        ]
        for p in self.patches:
            p.start()
            self.addCleanup(p.stop)

    def sleep(self, seconds):
        self.delays.append(seconds)
        self.now += seconds

    def response(self, *args, **kwargs):
        self.starts.append(self.now)
        return io.BytesIO(b'{"ok":true}')

    def test_successive_requests_are_spaced(self):
        with patch.object(assets, 'urlopen', side_effect=self.response):
            self.assertTrue(assets.fetch('/first')['ok'])
            self.assertTrue(assets.fetch('/second')['ok'])
        self.assertGreaterEqual(self.starts[1] - self.starts[0], assets.TONAPI_INTERVAL)

    def test_rate_limit_honors_retry_after(self):
        headers = Message()
        headers['Retry-After'] = '12'
        failure = HTTPError(assets.API, 429, 'rate limited', headers, None)
        with patch.object(assets, 'urlopen', side_effect=[failure, io.BytesIO(b'{"ok":true}')]):
            self.assertTrue(assets.fetch('/retry')['ok'])
        self.assertIn(12.0, self.delays)

    def test_client_error_is_not_retried(self):
        failure = HTTPError(assets.API, 404, 'not found', Message(), None)
        with patch.object(assets, 'urlopen', side_effect=failure) as request:
            with self.assertRaises(HTTPError):
                assets.fetch('/missing')
        self.assertEqual(request.call_count, 1)


if __name__ == '__main__':
    unittest.main()
