
import unittest
from prompts import TASK_PROMPTS, TASK_REQUIREMENTS


class PromptConfigurationTests(unittest.TestCase):

    def test_all_three_tasks_exist(self):
        self.assertEqual(len(TASK_PROMPTS), 3)
        self.assertEqual(set(TASK_PROMPTS), set(TASK_REQUIREMENTS))

    def test_medical_prompt_has_five_pros_and_cons(self):
        prompt = TASK_PROMPTS["Task 2 - Medical Automation"]
        self.assertIn("EXACTLY five numbered advantages", prompt)
        self.assertIn("EXACTLY five numbered disadvantages", prompt)

    def test_quantum_prompt_is_balanced(self):
        prompt = TASK_PROMPTS["Task 3 - AI vs Quantum Computing"]
        self.assertIn("does not automatically provide", prompt)
        self.assertIn("cannot generally replace AI", prompt)

    def test_ecommerce_prompt_has_risk_controls(self):
        prompt = TASK_PROMPTS["Task 1 - E-commerce Automation"]
        self.assertIn("Mitigation for every major risk", prompt)
        self.assertIn("fallback mechanisms", prompt)


if __name__ == "__main__":
    unittest.main()
