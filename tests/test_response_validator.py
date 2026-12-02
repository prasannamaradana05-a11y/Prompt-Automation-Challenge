
import unittest

from response_validator import validate_response
from exceptions import ResponseValidationError


class ResponseValidatorTests(unittest.TestCase):

    def test_empty_response_is_rejected(self):
        with self.assertRaises(ResponseValidationError):
            validate_response("Task 1 - E-commerce Automation", "")

    def test_valid_medical_response(self):
        response = """
## Advantages
1. Advantage one
2. Advantage two
3. Advantage three
4. Advantage four
5. Advantage five

## Disadvantages
1. Disadvantage one
2. Disadvantage two
3. Disadvantage three
4. Disadvantage four
5. Disadvantage five
"""
        self.assertTrue(
            validate_response("Task 2 - Medical Automation", response)
        )

    def test_medical_response_with_four_advantages_is_rejected(self):
        response = """
## Advantages
1. Advantage one
2. Advantage two
3. Advantage three
4. Advantage four

## Disadvantages
1. Disadvantage one
2. Disadvantage two
3. Disadvantage three
4. Disadvantage four
5. Disadvantage five
"""
        with self.assertRaises(ResponseValidationError):
            validate_response("Task 2 - Medical Automation", response)

    def test_valid_quantum_response(self):
        response = """
## Low-criticality
1. Point one
2. Point two
3. Point three
4. Point four
5. Point five

## Medium-criticality
1. Point one
2. Point two
3. Point three
4. Point four
5. Point five

## High-criticality
1. Point one
2. Point two
3. Point three
4. Point four
5. Point five
"""
        self.assertTrue(
            validate_response("Task 3 - AI vs Quantum Computing", response)
        )

    def test_quantum_response_missing_points_is_rejected(self):
        response = """
## Low-criticality
1. Point one
2. Point two

## Medium-criticality
1. Point one
2. Point two
3. Point three
4. Point four
5. Point five

## High-criticality
1. Point one
2. Point two
3. Point three
4. Point four
5. Point five
"""
        with self.assertRaises(ResponseValidationError):
            validate_response("Task 3 - AI vs Quantum Computing", response)



    def test_valid_ecommerce_response(self):
        response = """
## Advantages
1. Benefit one
2. Benefit two
3. Benefit three
4. Benefit four

## Disadvantages
1. Risk one
2. Risk two
3. Risk three
4. Risk four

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
Online product recommendations.

### Example 2
Automated order tracking.

### Example 3
Customer support chatbot.

## Conclusion
AI can improve e-commerce when properly supervised.
"""
        self.assertTrue(
            validate_response(
                "Task 1 - E-commerce Automation", response
            )
        )

    def test_ecommerce_response_missing_risks_is_rejected(self):
        response = """
## Advantages
1. Benefit one
2. Benefit two
3. Benefit three
4. Benefit four

## Disadvantages
1. Risk one
2. Risk two
3. Risk three
4. Risk four

## Risks and Mitigations
### 1. Pricing Errors
- **Mitigation:** Human approval.

## Practical Examples
### Example 1
Example one.

### Example 2
Example two.

### Example 3
Example three.

## Conclusion
A balanced conclusion.
"""
        with self.assertRaises(ResponseValidationError):
            validate_response(
                "Task 1 - E-commerce Automation", response
            )

    def test_ecommerce_response_missing_mitigations_is_rejected(self):
        response = """
## Advantages
1. Benefit one
2. Benefit two
3. Benefit three
4. Benefit four

## Disadvantages
1. Risk one
2. Risk two
3. Risk three
4. Risk four

## Risks and Mitigations
### 1. Pricing Errors
- **Mitigation:** Human approval.

### 2. Privacy Risks

### 3. Security Risks

### 4. Biased Decisions

## Practical Examples
### Example 1
Example one.

### Example 2
Example two.

### Example 3
Example three.

## Conclusion
A balanced conclusion.
"""
        with self.assertRaises(ResponseValidationError):
            validate_response(
                "Task 1 - E-commerce Automation", response
            )

if __name__ == "__main__":
    unittest.main()
