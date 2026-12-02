import unittest
from app import route


class RouteTests(unittest.TestCase):
    def test_greeting(self):
        self.assertEqual(route("/", True), (200, {"message": "Hello, world!"}))

    def test_paused(self):
        self.assertEqual(route("/readyz", False), (503, {"ready": False}))
        self.assertEqual(route("/livez", False), (200, {"alive": True}))

    def test_unknown(self):
        self.assertEqual(route("/missing", True)[0], 404)
