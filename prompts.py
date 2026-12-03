
"""Task-specific prompts for the automation challenge."""

TASK_PROMPTS = {
    "Task 1 - E-commerce Automation": """
Analyze whether AI can automate medium-criticality e-commerce tasks.

IMPORTANT: Follow the exact Markdown structure below because the
response is automatically validated.

## Definition and Feasibility
Define medium-criticality e-commerce tasks. Explain what makes a
task medium-criticality, which tasks AI can automate, and which
tasks require human judgment. Discuss feasibility using current
AI capabilities and realistic business scenarios.

## Advantages
Provide EXACTLY FOUR numbered advantages, numbered 1 to 4.

Use this format:
1. **Advantage:** Explanation.
2. **Advantage:** Explanation.
3. **Advantage:** Explanation.
4. **Advantage:** Explanation.

Discuss efficiency, scalability, customer support, cost management,
and improved decision-making.

## Disadvantages
Provide EXACTLY FOUR numbered disadvantages, numbered 1 to 4.

Use this format:
1. **Disadvantage:** Explanation.
2. **Disadvantage:** Explanation.
3. **Disadvantage:** Explanation.
4. **Disadvantage:** Explanation.

Discuss implementation costs, technical limitations, dependence
on data quality, reduced human interaction, and operational challenges.

## Risks and Mitigations
Provide EXACTLY FOUR numbered risk subheadings, numbered 1 to 4.
Each risk must have its own mitigation bullet using exactly
the label **Mitigation:**.

Group the following risk categories into four clear risk groups:
1. Privacy and security risks.
2. Pricing errors.
3. Algorithmic bias.
4. Hallucinations and unreliable automation.

Explain realistic scenarios, possible effects on customers and
businesses, and practical mitigation strategies.

Use this format:

### 1. Privacy and Security Risks
Explain the risk and give a realistic scenario.
- **Mitigation:** Explain how to reduce the risk.

### 2. Pricing Errors
Explain the risk and give a realistic scenario.
- **Mitigation:** Explain how to reduce the risk.

### 3. Algorithmic Bias
Explain the risk and give a realistic scenario.
- **Mitigation:** Explain how to reduce the risk.

### 4. Hallucinations and Unreliable Automation
Explain the risk and give a realistic scenario.
- **Mitigation:** Explain how to reduce the risk.

Do not create additional numbered risk headings.

## Practical Examples
Provide EXACTLY THREE detailed practical examples using
these exact subheadings:

### Example 1: AI-Powered Customer Support
Explain how an AI chatbot handles common customer questions,
order tracking, return policies, and routine complaints.
Describe a realistic customer interaction, benefits, possible
errors, and safeguards. Explain when it should transfer the
conversation to a human representative.

### Example 2: Automated Inventory Management
Explain how AI analyzes historical sales, current stock,
and demand patterns to recommend inventory replenishment.
Describe a realistic situation involving increased demand.
Discuss inaccurate predictions, stock shortages, and
human approval for important purchasing decisions.

### Example 3: AI-Assisted Dynamic Pricing
Explain how AI analyzes demand, competition, inventory,
and permitted pricing factors to recommend prices.
Give a realistic example of a price recommendation.
Discuss pricing errors, unfair pricing, monitoring,
transparent policies, and human approval for sensitive changes.

For every example, explain:
- The business problem.
- How AI performs the task.
- A realistic practical scenario.
- Expected benefits.
- Possible risks or failure situations.
- Human approval and supervision.
- Monitoring and fallback mechanisms.

Do not claim that AI guarantees error-free decisions.

## Conclusion
Give a balanced conclusion explaining which e-commerce tasks
AI can automate, which tasks require human approval, and how
responsible AI implementation can improve business operations.

Do not invent statistics. Use clear explanations and realistic examples.
""",

    "Task 2 - Medical Automation": """
Analyze whether AI can safely automate high-criticality medical tasks.

Follow this exact Markdown structure:

## Definition and Feasibility
Explain high-criticality medical tasks and AI feasibility.
Differentiate routine administrative automation from clinical
decision-making and life-critical medical procedures.
Explain why healthcare automation requires stronger safeguards.

## Advantages
Provide EXACTLY FIVE numbered advantages, numbered 1 to 5.

Discuss:
- Faster analysis of medical information.
- Assistance in medical image interpretation.
- Reduced administrative workload.
- Improved healthcare resource management.
- Support for clinical research and monitoring.

Explain each advantage with a realistic healthcare application.

## Disadvantages
Provide EXACTLY FIVE numbered disadvantages, numbered 1 to 5.

Discuss:
- Incorrect predictions and recommendations.
- Biased or incomplete training data.
- Patient privacy concerns.
- High implementation and maintenance costs.
- Overdependence on automated systems.

Explain possible consequences for healthcare providers
and patients.

## Risks
Explain major healthcare risks and practical mitigation strategies.

Cover:
- Incorrect clinical predictions.
- Patient data breaches.
- Algorithmic bias and unequal treatment.
- Automation failures and system downtime.
- Lack of transparency and accountability.

For each major risk, explain a realistic healthcare scenario,
its potential consequences, and specific safeguards.
Discuss clinician review, clinical validation, access controls,
audit trails, and fallback to established medical procedures.

## Practical Healthcare Examples
Give AT LEAST THREE realistic and detailed examples.

Include:
1. AI-assisted medical image analysis to flag potentially
   abnormal findings for radiologist review.
2. AI-assisted patient monitoring to identify warning patterns
   that healthcare professionals can investigate.
3. AI-assisted hospital administration for appointment scheduling,
   resource allocation, and medical record organization.

For every example, explain the healthcare problem, how AI works,
a realistic scenario, benefits, limitations, possible failure
situations, and the role of qualified healthcare professionals.

Do not present AI-generated outputs as confirmed diagnoses.
Do not suggest that AI independently prescribes treatment.

## Privacy
Explain why patient information must be protected.

Discuss informed consent where applicable, data minimization,
encryption, access control, secure storage, applicable healthcare
privacy regulations, auditability, and human accountability.

Use relevant examples. Do not imply that one country's privacy
law applies universally.

## Human Oversight
Explain why qualified clinicians must supervise AI systems.

Discuss clinician review, human accountability, appropriate
escalation procedures, and why patients should not be denied
appropriate medical attention because of an automated system.

## Conclusion
Define safe boundaries for medical AI automation.
Explain which administrative and decision-support activities
can benefit from AI and why diagnosis, treatment decisions,
and other high-risk clinical actions require qualified
professional judgment and appropriate oversight.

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

Compare AI and Quantum Computing in low-criticality applications.
Include realistic examples such as text generation, basic data
classification, recommendation systems, and experimental
quantum simulations.

Explain current capabilities, limitations, risks, and realistic
future scope. Distinguish widely available AI tools from
experimental or specialized quantum computing systems.

## Medium-criticality
Provide EXACTLY FIVE numbered comparison points, numbered 1 to 5.

Compare AI and Quantum Computing in medium-criticality applications.
Include realistic examples such as business forecasting,
financial risk analysis, logistics optimization, and scientific
research.

Explain how AI currently supports practical decision-making,
where quantum computing research may eventually contribute,
and why neither technology should be assumed to produce
reliable results without validation.

Discuss data quality, computational requirements, cost,
implementation complexity, and human supervision.

## High-criticality
Provide EXACTLY FIVE numbered comparison points, numbered 1 to 5.

Compare AI and Quantum Computing in high-criticality applications.
Include realistic examples such as healthcare decision support,
critical infrastructure, cybersecurity research, and
scientific simulations.

Explain safety requirements, limitations, reliability concerns,
validation needs, and consequences of incorrect results.

Discuss why high-impact decisions require expert supervision,
testing, and established safety procedures.

## Capabilities
Explain the current capabilities of AI and quantum computing.
Distinguish widely deployed AI applications from current
quantum computing capabilities and research.

## Limitations
Explain the limitations of both technologies, including
computational requirements, hardware constraints, cost,
reliability, scalability, and practical deployment challenges.

## Overall Comparison
Compare AI and Quantum Computing across:
- Core working principles.
- Current technological maturity.
- Computational speed and efficiency.
- Hardware and infrastructure requirements.
- Cost and accessibility.
- Reliability and limitations.
- Data handling and practical applications.
- Current commercial adoption.

Clearly distinguish classical AI computing from quantum computing.
Explain that quantum computing is not automatically faster
than classical computing and provides advantages only for
certain suitable problems.

## Future Scope
Summarize realistic future opportunities and limitations.

Explain possible hybrid approaches combining classical computing,
AI, and quantum computing research.

Discuss potential future optimization, scientific discovery,
and specialized computational applications.

Explain that quantum computing does not automatically provide
speedups and cannot generally replace AI.
Distinguish current AI applications from experimental quantum
computing and avoid presenting theoretical possibilities
as established real-world capabilities.

Do not add extra numbered comparison points inside the
three criticality sections.
""",
}


TASK_REQUIREMENTS = {
    "Task 1 - E-commerce Automation":
        "Exactly 4 benefits | Exactly 4 risks with mitigations | 3 examples | Conclusion",

    "Task 2 - Medical Automation":
        "Exactly 5 advantages | Exactly 5 disadvantages | Risks | Privacy | Human oversight",

    "Task 3 - AI vs Quantum Computing":
        "3 criticality levels | Exactly 5 comparisons per level | Capabilities | Limitations | Future scope",
}
