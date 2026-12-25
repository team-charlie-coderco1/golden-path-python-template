import threading
import unittest
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer

from app import ServiceHandler


class ServiceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(
            ("127.0.0.1", 0), ServiceHandler
        )
        cls.thread = threading.Thread(
            target=cls.server.serve_forever,
            daemon=True,
        )
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()

    def assert_endpoint(self, path, status, body):
        connection = HTTPConnection(
            "127.0.0.1",
            self.server.server_port,
            timeout=5,
        )

        try:
            connection.request("GET", path)
            response = connection.getresponse()

            self.assertEqual(response.status, status)
            self.assertEqual(
                response.read().decode("utf-8"), body
            )
        finally:
            connection.close()

    def test_root(self):
        self.assert_endpoint(
            "/", 200,
            "Hello from the Golden Path Python service!",
        )

    def test_healthz(self):
        self.assert_endpoint("/healthz", 200, "healthy")

    def test_readyz(self):
        self.assert_endpoint("/readyz", 200, "ready")

    def test_unknown_path(self):
        self.assert_endpoint("/unknown", 404, "Not found")


if __name__ == "__main__":
    unittest.main()
