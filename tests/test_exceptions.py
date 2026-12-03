
import unittest

from exceptions import (
    PromptAutomationError,
    ModelInitializationError,
    ModelRequestError,
    ResponseValidationError
)


class ExceptionTests(unittest.TestCase):

    def test_model_error_inherits_base_exception(self):
        error = ModelInitializationError("Model failed")
        self.assertIsInstance(error, PromptAutomationError)

    def test_model_request_error_inherits_base_exception(self):
        error = ModelRequestError("Request failed")
        self.assertIsInstance(error, PromptAutomationError)

    def test_response_error_inherits_base_exception(self):
        error = ResponseValidationError("Invalid response")
        self.assertIsInstance(error, PromptAutomationError)

    def test_custom_error_messages(self):
        error = ResponseValidationError("Empty response")
        self.assertEqual(str(error), "Empty response")

    def test_model_initialization_error_message(self):
        error = ModelInitializationError("Unable to initialize Gemini")
        self.assertEqual(str(error), "Unable to initialize Gemini")

    def test_model_request_error_message(self):
        error = ModelRequestError("Gemini request failed")
        self.assertEqual(str(error), "Gemini request failed")


if __name__ == "__main__":
    unittest.main()
