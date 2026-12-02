
"""Task-specific prompts for the automation challenge."""

TASK_PROMPTS = {
    "Task 1 - E-commerce Automation": """
Analyze whether AI can automate medium-criticality e-commerce tasks.

Include:
1. Definition and feasibility.
2. At least four benefits.
3. At least four risks.
4. Mitigation for every major risk.
5. Three practical examples with safeguards.
6. A balanced conclusion.

Discuss privacy, security, pricing errors, bias, hallucinations,
human approval, monitoring, and fallback mechanisms.
Do not invent statistics.
""",

    "Task 2 - Medical Automation": """
Analyze whether AI can safely automate high-criticality medical tasks.

Include:
1. Definition and feasibility.
2. EXACTLY five numbered advantages.
3. EXACTLY five numbered disadvantages.
4. Major risks and their mitigation strategies.
5. Practical healthcare examples.
6. Clinician supervision and patient privacy.
7. A conclusion defining safe boundaries.

Treat AI as decision support, not a replacement for qualified
medical professionals. Do not provide patient-specific medical advice.
""",

    "Task 3 - AI vs Quantum Computing": """
Compare AI and Quantum Computing across low, medium, and
high-criticality tasks.

For EACH criticality level:
1. Give EXACTLY five numbered comparison points.
2. Explain current capabilities.
3. Explain limitations.
4. Discuss risks.
5. Explain realistic future scope.

Compare cost, maturity, speed, reliability, data handling,
and practical applications.

Explain that quantum computing does not automatically provide
speedups and cannot generally replace AI. Distinguish current
AI applications from experimental quantum computing.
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
