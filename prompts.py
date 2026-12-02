
"""Task-specific prompts for the automation challenge."""

TASK_PROMPTS = {
    "Task 1 - E-commerce Automation": """
Analyze whether AI can automate medium-criticality e-commerce tasks.

IMPORTANT: Follow the exact Markdown structure below because the
response is automatically validated.

## Definition and Feasibility
Define medium-criticality e-commerce tasks and explain whether AI
can automate them.

## Advantages
Provide AT LEAST FOUR numbered advantages.
Use this exact format:
1. **Advantage:** Explanation.
2. **Advantage:** Explanation.
3. **Advantage:** Explanation.
4. **Advantage:** Explanation.

## Disadvantages
Provide AT LEAST FOUR numbered disadvantages.
Use this exact format:
1. **Disadvantage:** Explanation.
2. **Disadvantage:** Explanation.
3. **Disadvantage:** Explanation.
4. **Disadvantage:** Explanation.

## Risks and Mitigations
Include AT LEAST FOUR numbered risk subheadings.
Provide Mitigation for every major risk using a bullet
with exactly the label **Mitigation:**.

Example format:
### 1. Privacy Risks
Explain the risk.
- **Mitigation:** Explain how to reduce the risk.

### 2. Security Risks
Explain the risk.
- **Mitigation:** Explain how to reduce the risk.

Include risks involving privacy, security, pricing errors,
bias, hallucinations, and unreliable automation.

## Practical Examples
Provide AT LEAST THREE practical examples using these exact
subheadings:
### Example 1: [Title]
Explain the use case and its safeguards.

### Example 2: [Title]
Explain the use case and its safeguards.

### Example 3: [Title]
Explain the use case and its safeguards.

Discuss human approval, monitoring, and fallback mechanisms.

## Conclusion
Give a balanced conclusion explaining which e-commerce tasks
AI can automate and where human supervision is necessary.

Do not invent statistics. Use clear explanations and realistic examples.
""",

    "Task 2 - Medical Automation": """
Analyze whether AI can safely automate high-criticality medical tasks.

Follow this exact Markdown structure:

## Definition and Feasibility
Explain high-criticality medical tasks and AI feasibility.

## Advantages
Provide EXACTLY five numbered advantages.
Use EXACTLY five numbered advantages, numbered from 1 to 5.

## Disadvantages
Provide EXACTLY five numbered disadvantages.
Use EXACTLY five numbered disadvantages, numbered from 1 to 5.

## Major Risks and Mitigations
Explain major healthcare risks and practical mitigation strategies.

## Practical Healthcare Examples
Give realistic examples of AI in healthcare.

## Clinician Supervision and Patient Privacy
Explain why qualified clinicians must supervise AI and how
patient information should be protected.

## Conclusion
Define safe boundaries for medical AI automation.

Treat AI as decision support, not a replacement for qualified
medical professionals. Do not provide patient-specific medical advice.
Do not add extra numbered advantages or disadvantages.
""",

    "Task 3 - AI vs Quantum Computing": """
Compare AI and Quantum Computing across low, medium, and
high-criticality tasks.

Follow this exact Markdown structure:

## Low-criticality
Provide EXACTLY FIVE numbered comparison points, numbered 1 to 5.
Explain current capabilities, limitations, risks, and realistic future scope.

## Medium-criticality
Provide EXACTLY FIVE numbered comparison points, numbered 1 to 5.
Explain current capabilities, limitations, risks, and realistic future scope.

## High-criticality
Provide EXACTLY FIVE numbered comparison points, numbered 1 to 5.
Explain current capabilities, limitations, risks, and realistic future scope.

## Overall Comparison
Compare cost, maturity, speed, reliability, data handling,
and practical applications.

## Conclusion and Future Scope
Summarize realistic future opportunities and limitations.

Explain that quantum computing does not automatically provide
speedups and cannot generally replace AI. Distinguish current
AI applications from experimental quantum computing.

Do not add extra numbered comparison points inside the
three criticality sections.
""",
}

TASK_REQUIREMENTS = {
    "Task 1 - E-commerce Automation":
        "Feasibility | 4 benefits | 4 risks | Mitigations | 3 examples | Conclusion",

    "Task 2 - Medical Automation":
        "Exactly 5 advantages | Exactly 5 disadvantages | Risks | Privacy | Human oversight",

    "Task 3 - AI vs Quantum Computing":
        "3 criticality levels | Exactly 5 comparisons per level | Capabilities | Limitations | Future scope",
}
