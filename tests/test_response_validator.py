
import unittest

from response_validator import validate_response
from exceptions import ResponseValidationError


TASK_1 = "Task 1 - E-commerce Automation"
TASK_2 = "Task 2 - Medical Automation"
TASK_3 = "Task 3 - AI vs Quantum Computing"


class ResponseValidatorTests(unittest.TestCase):

    def test_empty_response_is_rejected(self):
        with self.assertRaises(ResponseValidationError):
            validate_response(TASK_1, "")

    def test_non_string_response_is_rejected(self):
        with self.assertRaises(ResponseValidationError):
            validate_response(TASK_1, None)

    def test_unknown_task_is_rejected(self):
        with self.assertRaises(ResponseValidationError):
            validate_response("Unknown Task", "Some response")

    def ecommerce_response(self):
        return """
## Advantages
1. One
2. Two
3. Three
4. Four

## Disadvantages
1. One
2. Two
3. Three
4. Four

## Risks and Mitigations
### 1. Pricing Errors
- **Mitigation:** Human approval.

### 2. Privacy Risks
- **Mitigation:** Data encryption.

### 3. Security Risks
- **Mitigation:** Security monitoring.

### 4. Biased Decisions
- **Mitigation:** Regular audits.

## Practical Examples
### Example 1
One.

### Example 2
Two.

### Example 3
Three.

## Conclusion
A balanced conclusion.
"""

    def medical_response(self):
        return """
## Advantages
1. One
2. Two
3. Three
4. Four
5. Five

## Disadvantages
1. One
2. Two
3. Three
4. Four
5. Five

## Risks
Medical risks and safety concerns.

## Privacy
Patient data protection and confidentiality.

## Human Oversight
Qualified clinicians review important decisions.
"""

    def quantum_response(self):
        return """
## Low-criticality
1. One
2. Two
3. Three
4. Four
5. Five

## Medium-criticality
1. One
2. Two
3. Three
4. Four
5. Five

## High-criticality
1. One
2. Two
3. Three
4. Four
5. Five

## Capabilities
Current AI and quantum capabilities.

## Limitations
Technical and practical limitations.

## Future Scope
Potential future developments.
"""

    # E-commerce tests

    def test_valid_ecommerce_response(self):
        self.assertTrue(
            validate_response(TASK_1, self.ecommerce_response())
        )

    def test_ecommerce_five_risks_rejected(self):
        response = self.ecommerce_response().replace(
            "## Practical Examples",
            "### 5. Extra Risk\n- **Mitigation:** Human review.\n\n"
            "## Practical Examples"
        )

        with self.assertRaises(ResponseValidationError):
            validate_response(TASK_1, response)

    def test_ecommerce_missing_risk_rejected(self):
        response = self.ecommerce_response().replace(
            "### 4. Biased Decisions\n- **Mitigation:** Regular audits.",
            ""
        )

        with self.assertRaises(ResponseValidationError):
            validate_response(TASK_1, response)

    def test_ecommerce_missing_mitigation_rejected(self):
        response = self.ecommerce_response().replace(
            "- **Mitigation:** Data encryption.",
            ""
        )

        with self.assertRaises(ResponseValidationError):
            validate_response(TASK_1, response)

    def test_ecommerce_missing_conclusion_rejected(self):
        response = self.ecommerce_response().replace(
            "## Conclusion\nA balanced conclusion.",
            ""
        )

        with self.assertRaises(ResponseValidationError):
            validate_response(TASK_1, response)

    def test_ecommerce_missing_example_rejected(self):
        response = self.ecommerce_response().replace(
            "### Example 3\nThree.",
            ""
        )

        with self.assertRaises(ResponseValidationError):
            validate_response(TASK_1, response)

    def test_ecommerce_five_advantages_rejected(self):
        response = self.ecommerce_response().replace(
            "4. Four\n\n## Disadvantages",
            "4. Four\n5. Five\n\n## Disadvantages"
        )

        with self.assertRaises(ResponseValidationError):
            validate_response(TASK_1, response)

    # Medical tests

    def test_valid_medical_response(self):
        self.assertTrue(
            validate_response(TASK_2, self.medical_response())
        )

    def test_medical_missing_privacy_rejected(self):
        response = self.medical_response().replace(
            "## Privacy\nPatient data protection and confidentiality.",
            ""
        )

        with self.assertRaises(ResponseValidationError):
            validate_response(TASK_2, response)

    def test_medical_missing_risks_rejected(self):
        response = self.medical_response().replace(
            "## Risks\nMedical risks and safety concerns.",
            ""
        )

        with self.assertRaises(ResponseValidationError):
            validate_response(TASK_2, response)

    def test_medical_missing_human_oversight_rejected(self):
        response = self.medical_response().replace(
            "## Human Oversight\nQualified clinicians review important decisions.",
            ""
        )

        with self.assertRaises(ResponseValidationError):
            validate_response(TASK_2, response)

    def test_medical_six_advantages_rejected(self):
        response = self.medical_response().replace(
            "5. Five\n\n## Disadvantages",
            "5. Five\n6. Six\n\n## Disadvantages"
        )

        with self.assertRaises(ResponseValidationError):
            validate_response(TASK_2, response)

    # Quantum tests

    def test_valid_quantum_response(self):
        self.assertTrue(
            validate_response(TASK_3, self.quantum_response())
        )

    def test_quantum_missing_heading_rejected(self):
        response = self.quantum_response().replace(
            "## High-criticality\n1. One\n2. Two\n3. Three\n4. Four\n5. Five",
            ""
        )

        with self.assertRaises(ResponseValidationError):
            validate_response(TASK_3, response)

    def test_quantum_missing_points_rejected(self):
        response = self.quantum_response().replace(
            "## Low-criticality\n1. One\n2. Two\n3. Three\n4. Four\n5. Five",
            "## Low-criticality\n1. One\n2. Two"
        )

        with self.assertRaises(ResponseValidationError):
            validate_response(TASK_3, response)

    def test_quantum_missing_future_scope_rejected(self):
        response = self.quantum_response().replace(
            "## Future Scope\nPotential future developments.",
            ""
        )

        with self.assertRaises(ResponseValidationError):
            validate_response(TASK_3, response)

    def test_quantum_missing_capabilities_rejected(self):
        response = self.quantum_response().replace(
            "## Capabilities\nCurrent AI and quantum capabilities.",
            ""
        )

        with self.assertRaises(ResponseValidationError):
            validate_response(TASK_3, response)

    def test_quantum_missing_limitations_rejected(self):
        response = self.quantum_response().replace(
            "## Limitations\nTechnical and practical limitations.",
            ""
        )

        with self.assertRaises(ResponseValidationError):
            validate_response(TASK_3, response)


if __name__ == "__main__":
    unittest.main()
