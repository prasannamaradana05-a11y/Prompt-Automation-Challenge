
import unittest

from security import get_api_key, APIKeyError, is_placeholder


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
        placeholders = [
            "your_gemini_api_key_here",
            "your_api_key",
            "your_api_key_here",
            "placeholder",
            "changeme",
            "change_me",
            "replace_me",
            "insert_api_key",
            "api_key_here",
            "xxx",
            "xxxx",
        ]

        for value in placeholders:
            with self.subTest(value=value):
                with self.assertRaises(APIKeyError):
                    get_api_key({"GOOGLE_API_KEY": value})

    def test_api_key_whitespace_is_removed(self):
        result = get_api_key({
            "GOOGLE_API_KEY": "  test_key_123  "
        })
        self.assertEqual(result, "test_key_123")

    def test_placeholder_detection_is_case_insensitive(self):
        self.assertTrue(is_placeholder("YOUR_API_KEY_HERE"))
        self.assertTrue(is_placeholder("PLACEHOLDER"))

    def test_placeholder_patterns(self):
        values = [
            "your_gemini_key",
            "replace-this-key",
            "insert_api_key",
            "<YOUR_API_KEY>",
            "placeholder_value",
            "example_key",
        ]

        for value in values:
            with self.subTest(value=value):
                self.assertTrue(is_placeholder(value))

    def test_non_string_api_key(self):
        with self.assertRaises(APIKeyError):
            get_api_key({"GOOGLE_API_KEY": 123})

    def test_none_api_key(self):
        with self.assertRaises(APIKeyError):
            get_api_key({"GOOGLE_API_KEY": None})


if __name__ == "__main__":
    unittest.main()
