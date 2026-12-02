
import unittest

from security import get_api_key, APIKeyError


class SecurityTests(unittest.TestCase):

    def test_valid_api_key(self):
        result = get_api_key({
            "GOOGLE_API_KEY": "test_key_123"
        })
        self.assertEqual(result, "test_key_123")

    def test_missing_api_key(self):
        with self.assertRaises(APIKeyError):
            get_api_key({})

    def test_empty_api_key(self):
        with self.assertRaises(APIKeyError):
            get_api_key({"GOOGLE_API_KEY": "   "})

    def test_placeholder_api_key(self):
        with self.assertRaises(APIKeyError):
            get_api_key({
                "GOOGLE_API_KEY": "your_gemini_api_key_here"
            })

    def test_api_key_whitespace_is_removed(self):
        result = get_api_key({
            "GOOGLE_API_KEY": "  test_key_123  "
        })
        self.assertEqual(result, "test_key_123")


if __name__ == "__main__":
    unittest.main()
