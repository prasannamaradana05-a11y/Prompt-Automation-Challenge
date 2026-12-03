
import re

from exceptions import ResponseValidationError


TASK_1 = "Task 1 - E-commerce Automation"
TASK_2 = "Task 2 - Medical Automation"
TASK_3 = "Task 3 - AI vs Quantum Computing"


def clean_heading(heading):
    """Normalize a Markdown heading."""

    heading = re.sub(r"\*\*", "", heading)
    heading = re.sub(r"`", "", heading)
    return heading.strip().lower()


def get_heading_info(line):
    """Return heading level and text."""

    match = re.match(
        r"^[ \t]*(#{1,6})[ \t]+(.+?)[ \t]*#*[ \t]*$",
        line
    )

    if not match:
        return None, None

    return len(match.group(1)), clean_heading(match.group(2))


def extract_section(lines, heading_names):
    """Extract a section until the next heading of equal or higher level."""

    if isinstance(heading_names, str):
        heading_names = [heading_names]

    accepted = [name.lower() for name in heading_names]

    for index, line in enumerate(lines):
        level, heading = get_heading_info(line)

        if level is None:
            continue

        if heading not in accepted:
            continue

        content = []

        for next_line in lines[index + 1:]:
            next_level, _ = get_heading_info(next_line)

            if next_level is not None and next_level <= level:
                break

            content.append(next_line)

        return "\n".join(content).strip()

    return None


def required_section(lines, heading_names, message):
    """Return a required non-empty section."""

    section = extract_section(lines, heading_names)

    if section is None or not section.strip():
        raise ResponseValidationError(message)

    return section


def get_numbered_items(section):
    """Extract sequential numbered list items."""

    if not section:
        return []

    return [
        int(number)
        for number in re.findall(
            r"(?m)^[ \t]*(\d+)[.)][ \t]+\S.*$",
            section
        )
    ]


def validate_numbering(section, count):
    """Require exactly the specified number of sequential items."""

    numbers = get_numbered_items(section)

    return numbers == list(range(1, count + 1))


def validate_ecommerce(lines):

    advantages = required_section(
        lines,
        "advantages",
        "Missing or empty Advantages section."
    )

    disadvantages = required_section(
        lines,
        "disadvantages",
        "Missing or empty Disadvantages section."
    )

    risks = required_section(
        lines,
        ["risks and mitigations", "risks"],
        "Missing or empty Risks and Mitigations section."
    )

    examples = required_section(
        lines,
        ["practical examples", "examples"],
        "Missing or empty Practical Examples section."
    )

    required_section(
        lines,
        "conclusion",
        "Missing or empty Conclusion section."
    )

    if not validate_numbering(advantages, 4):
        raise ResponseValidationError(
            "Exactly four sequentially numbered advantages are required."
        )

    if not validate_numbering(disadvantages, 4):
        raise ResponseValidationError(
            "Exactly four sequentially numbered disadvantages are required."
        )

    risk_matches = list(re.finditer(
        r"(?im)^[ \t]*#{1,6}[ \t]+(?:\*\*)?(\d+)[.)][ \t]+.+$",
        risks
    ))

    risk_numbers = [int(match.group(1)) for match in risk_matches]

    if risk_numbers != [1, 2, 3, 4]:
        raise ResponseValidationError(
            "Exactly four sequentially numbered risks are required."
        )

    for index, match in enumerate(risk_matches):

        start = match.end()

        end = (
            risk_matches[index + 1].start()
            if index + 1 < len(risk_matches)
            else len(risks)
        )

        risk_block = risks[start:end]

        if not re.search(
            r"(?im)^[ \t]*[-*][ \t]*\*\*Mitigation:",
            risk_block
        ):
            raise ResponseValidationError(
                f"Risk {risk_numbers[index]} is missing its mitigation."
            )

    example_numbers = re.findall(
        r"(?im)^[ \t]*#{1,6}[ \t]+Example[ \t]+(\d+)\b",
        examples
    )

    if example_numbers != ["1", "2", "3"]:
        raise ResponseValidationError(
            "Exactly three practical examples numbered 1, 2 and 3 are required."
        )


def validate_medical(lines):

    advantages = required_section(
        lines,
        "advantages",
        "Missing or empty Advantages section."
    )

    disadvantages = required_section(
        lines,
        "disadvantages",
        "Missing or empty Disadvantages section."
    )

    required_section(
        lines,
        ["risks", "risks and challenges"],
        "Missing or empty Risks section."
    )

    required_section(
        lines,
        ["privacy", "data privacy", "privacy and security"],
        "Missing or empty Privacy section."
    )

    required_section(
        lines,
        ["human oversight", "human supervision"],
        "Missing or empty Human Oversight section."
    )

    if not validate_numbering(advantages, 5):
        raise ResponseValidationError(
            "Exactly five sequentially numbered advantages are required."
        )

    if not validate_numbering(disadvantages, 5):
        raise ResponseValidationError(
            "Exactly five sequentially numbered disadvantages are required."
        )


def validate_quantum(lines):

    for level in ["low", "medium", "high"]:

        section = required_section(
            lines,
            f"{level}-criticality",
            f"Missing or empty {level}-criticality section."
        )

        if not validate_numbering(section, 5):
            raise ResponseValidationError(
                f"{level.capitalize()}-criticality must contain "
                "exactly five sequentially numbered points."
            )

    required_section(
        lines,
        ["capabilities", "current capabilities"],
        "Missing or empty Capabilities section."
    )

    required_section(
        lines,
        ["limitations", "current limitations"],
        "Missing or empty Limitations section."
    )

    required_section(
        lines,
        ["future scope", "future prospects"],
        "Missing or empty Future Scope section."
    )


def validate_response(task, content):
    """Validate AI-generated responses."""

    if not isinstance(content, str) or not content.strip():
        raise ResponseValidationError(
            "The AI response is empty or invalid."
        )

    lines = content.splitlines()

    if task == TASK_1:
        validate_ecommerce(lines)

    elif task == TASK_2:
        validate_medical(lines)

    elif task == TASK_3:
        validate_quantum(lines)

    else:
        raise ResponseValidationError(
            f"Unsupported task: {task}"
        )

    return True
