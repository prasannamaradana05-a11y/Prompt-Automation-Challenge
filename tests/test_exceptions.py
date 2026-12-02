
import unittest

from exceptions import (
    PromptAutomationError,
    ModelInitializationError,
    ResponseValidationError
)


class ExceptionTests(unittest.TestCase):

    def test_model_error_inherits_base_exception(self):
        error = ModelInitializationError("Model failed")
        self.assertIsInstance(error, PromptAutomationError)

    def test_response_error_inherits_base_exception(self):
        error = ResponseValidationError("Invalid response")
        self.assertIsInstance(error, PromptAutomationError)

    def test_custom_error_messages(self):
        error = ResponseValidationError("Empty response")
        self.assertEqual(str(error), "Empty response")


if __name__ == "__main__":
    unittest.main()
