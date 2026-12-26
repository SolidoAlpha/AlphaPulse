import unittest
from unittest.mock import patch
import alphapulse


class TestAlphaPulse(unittest.TestCase):
    def test_probe_http_unreachable(self):
        with patch("urllib.request.urlopen", side_effect=OSError("connection refused")):
            res = alphapulse.probe_http("http://127.0.0.1:9999")
            self.assertFalse(res["ok"])
            self.assertIn("connection refused", res["error"])

    def test_probe_ollama_down(self):
        with patch("alphapulse.probe_http", return_value={"url": "http://127.0.0.1:11434/api/tags", "ok": False, "error": "down"}):
            res = alphapulse.probe_ollama("http://127.0.0.1:11434")
            self.assertFalse(res["ok"])
            self.assertEqual(res["models"], [])


if __name__ == "__main__":
    unittest.main()
