
import unittest

from prompts import TASK_PROMPTS, TASK_REQUIREMENTS


class PromptConfigurationTests(unittest.TestCase):

    def test_all_three_tasks_exist(self):
        expected_tasks = {
            "Task 1 - E-commerce Automation",
            "Task 2 - Medical Automation",
            "Task 3 - AI vs Quantum Computing"
        }

        self.assertEqual(set(TASK_PROMPTS), expected_tasks)
        self.assertEqual(set(TASK_PROMPTS), set(TASK_REQUIREMENTS))

    def test_medical_prompt_has_five_pros_and_cons(self):
        prompt = TASK_PROMPTS["Task 2 - Medical Automation"].lower()

        self.assertIn("exactly five numbered advantages", prompt)
        self.assertIn("exactly five numbered disadvantages", prompt)

    def test_quantum_prompt_is_balanced(self):
        prompt = TASK_PROMPTS["Task 3 - AI vs Quantum Computing"].lower()

        self.assertIn("does not automatically provide", prompt)
        self.assertIn("cannot generally replace ai", prompt)

    def test_ecommerce_prompt_has_risk_controls(self):
        prompt = TASK_PROMPTS["Task 1 - E-commerce Automation"].lower()

        self.assertIn("mitigation", prompt)
        self.assertIn("fallback mechanisms", prompt)

        self.assertIn("exactly four numbered risk subheadings", prompt)
        self.assertIn("exactly four numbered advantages", prompt)
        self.assertIn("exactly four numbered disadvantages", prompt)

    def test_task_requirements_are_not_empty(self):
        for task, requirement in TASK_REQUIREMENTS.items():
            with self.subTest(task=task):
                self.assertTrue(requirement.strip())

    def test_medical_prompt_has_privacy_and_oversight(self):
        prompt = TASK_PROMPTS["Task 2 - Medical Automation"]

        self.assertIn("## Privacy", prompt)
        self.assertIn("## Human Oversight", prompt)

    def test_quantum_prompt_has_required_sections(self):
        prompt = TASK_PROMPTS["Task 3 - AI vs Quantum Computing"]

        self.assertIn("## Capabilities", prompt)
        self.assertIn("## Limitations", prompt)
        self.assertIn("## Future Scope", prompt)


if __name__ == "__main__":
    unittest.main()
