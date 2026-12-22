import os
import threading
import unittest

from fastapi.testclient import TestClient

os.environ.setdefault("PRAVAH_COMMIT", "c" * 40)

import app  # noqa: E402
from pravah_demo import PRODUCT_NAME  # noqa: E402


class ApiTest(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app.app)

    def test_health_returns_ok(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content, b"ok")

    def test_status_returns_library_payload(self):
        response = self.client.get("/api/status")
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertEqual(payload["product"], PRODUCT_NAME)
        self.assertTrue(payload["ok"])
        self.assertEqual(payload["service_commit"], "c" * 40)

    def test_other_path_returns_404(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 404)

    def test_health_allows_browser_fetch_from_frontend_origin(self):
        response = self.client.get("/health", headers={"Origin": "http://127.0.0.1:8081"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.headers.get("access-control-allow-origin"), "*")


if __name__ == "__main__":
    unittest.main()