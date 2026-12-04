
import os
import unittest
from unittest.mock import patch

from security import get_api_key, APIKeyError, is_placeholder


class SecurityTests(unittest.TestCase):

    def test_valid_api_key(self):
        result = get_api_key({
            "GOOGLE_API_KEY": "valid_key_12345"
        })
        self.assertEqual(result, "valid_key_12345")

    def test_missing_api_key(self):
        with self.assertRaises(APIKeyError):
            get_api_key({})

    def test_empty_api_key(self):
        for value in ["", " ", "   ", "\t\n"]:
            with self.subTest(value=repr(value)):
                with self.assertRaises(APIKeyError):
                    get_api_key({"GOOGLE_API_KEY": value})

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

    def test_additional_placeholder_patterns(self):
        placeholders = [
            "your-gemini-key",
            "replace-this-key",
            "insert-your-key",
            "<YOUR_API_KEY>",
            "placeholder_value",
            "example_key",
            "example-secret",
        ]

        for value in placeholders:
            with self.subTest(value=value):
                self.assertTrue(is_placeholder(value))

    def test_placeholder_detection_is_case_insensitive(self):
        values = [
            "YOUR_API_KEY_HERE",
            "PLACEHOLDER",
            "REPLACE-THIS-KEY",
            "EXAMPLE_KEY",
        ]

        for value in values:
            with self.subTest(value=value):
                self.assertTrue(is_placeholder(value))

    def test_placeholder_detection_with_whitespace(self):
        self.assertTrue(is_placeholder("  placeholder  "))
        self.assertTrue(is_placeholder(" YOUR_API_KEY "))

    def test_api_key_whitespace_is_removed(self):
        result = get_api_key({
            "GOOGLE_API_KEY": "  valid_key_12345  "
        })
        self.assertEqual(result, "valid_key_12345")

    def test_non_string_api_key(self):
        with self.assertRaises(APIKeyError):
            get_api_key({"GOOGLE_API_KEY": 123})

    def test_none_api_key(self):
        with self.assertRaises(APIKeyError):
            get_api_key({"GOOGLE_API_KEY": None})

    def test_valid_key_from_system_environment(self):
        with patch.dict(
            os.environ,
            {"GOOGLE_API_KEY": "environment_test_key"},
            clear=True
        ):
            result = get_api_key()

        self.assertEqual(result, "environment_test_key")

    def test_missing_key_from_system_environment(self):
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(APIKeyError):
                get_api_key()

    def test_placeholder_from_system_environment(self):
        with patch.dict(
            os.environ,
            {"GOOGLE_API_KEY": "your_api_key_here"},
            clear=True
        ):
            with self.assertRaises(APIKeyError):
                get_api_key()

    def test_custom_environment_does_not_depend_on_system_environment(self):
        with patch.dict(
            os.environ,
            {"GOOGLE_API_KEY": "system_environment_key"},
            clear=True
        ):
            result = get_api_key({
                "GOOGLE_API_KEY": "custom_environment_key"
            })

        self.assertEqual(result, "custom_environment_key")


if __name__ == "__main__":
    unittest.main()
