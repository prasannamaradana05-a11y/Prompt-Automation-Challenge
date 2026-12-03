
import re

from exceptions import ResponseValidationError


def get_numbered_items(section):
    """Count numbered points in a section."""
    return re.findall(
        r"(?m)^[ \t]*\d+[.)][ \t]+.+",
        section
    )


def extract_section(lines, heading_pattern):
    """Extract a section while preserving nested headings."""

    start_index = None
    heading_level = None

    for index, line in enumerate(lines):
        match = re.match(heading_pattern, line, re.IGNORECASE)

        if match:
            start_index = index

            level_match = re.match(
                r"^[ \t]*(#{1,6})[ \t]+",
                line
            )

            if level_match:
                heading_level = len(level_match.group(1))

            break

    if start_index is None:
        return ""

    section_lines = []

    for line in lines[start_index + 1:]:

        if heading_level is not None:
            next_heading = re.match(
                r"^[ \t]*(#{1,6})[ \t]+",
                line
            )

            if next_heading:
                next_level = len(next_heading.group(1))

                if next_level <= heading_level:
                    break

        section_lines.append(line)

    return "\n".join(section_lines)


def validate_response(task, content):
    """Validate generated content against task requirements."""

    if not isinstance(content, str) or not content.strip():
        raise ResponseValidationError(
            "The AI response is empty or invalid."
        )

    # Split the response only once and reuse the lines.
    lines = content.splitlines()

    # TASK 1: E-commerce Automation
    if task == "Task 1 - E-commerce Automation":

        advantages = extract_section(
            lines,
            r"^[ \t]*#{1,6}[ \t]+Advantages\b"
        )

        disadvantages = extract_section(
            lines,
            r"^[ \t]*#{1,6}[ \t]+Disadvantages\b"
        )

        risks = extract_section(
            lines,
            r"^[ \t]*#{1,6}[ \t]+Risks and Mitigations\b"
        )

        examples = extract_section(
            lines,
            r"^[ \t]*#{1,6}[ \t]+Practical Examples\b"
        )

        conclusion = extract_section(
            lines,
            r"^[ \t]*#{1,6}[ \t]+Conclusion\b"
        )

        if len(get_numbered_items(advantages)) < 4:
            raise ResponseValidationError(
                "E-commerce response must contain at least "
                "four numbered advantages."
            )

        if len(get_numbered_items(disadvantages)) < 4:
            raise ResponseValidationError(
                "E-commerce response must contain at least "
                "four numbered disadvantages."
            )

        risk_items = re.findall(
            r"(?m)^[ \t]*#{1,6}[ \t]+(?:\*\*)?\d+[.)][ \t]+.+",
            risks
        )

        if len(risk_items) < 4:
            raise ResponseValidationError(
                "E-commerce response must contain at least "
                "four numbered risks."
            )

        mitigations = re.findall(
            r"(?im)^[ \t]*[-*][ \t]*\*\*Mitigation:",
            risks
        )

        if len(mitigations) < 4:
            raise ResponseValidationError(
                "E-commerce response must provide mitigation "
                "strategies for at least four risks."
            )

        example_items = re.findall(
            r"(?im)^[ \t]*#{1,6}[ \t]+Example[ \t]+\d+\b",
            examples
        )

        if len(example_items) < 3:
            raise ResponseValidationError(
                "E-commerce response must contain at least "
                "three practical examples."
            )

        if not conclusion.strip():
            raise ResponseValidationError(
                "E-commerce response must contain a conclusion."
            )

    # TASK 2: Medical Automation
    elif task == "Task 2 - Medical Automation":

        advantages_section = extract_section(
            lines,
            r"^[ \t]*(?:#{1,6}[ \t]*)?(?:\*\*)?Advantages\b"
        )

        disadvantages_section = extract_section(
            lines,
            r"^[ \t]*(?:#{1,6}[ \t]*)?(?:\*\*)?Disadvantages\b"
        )

        advantages = get_numbered_items(advantages_section)
        disadvantages = get_numbered_items(disadvantages_section)

        if len(advantages) != 5 or len(disadvantages) != 5:
            raise ResponseValidationError(
                "Medical response must contain exactly five "
                "numbered advantages and five numbered disadvantages."
            )

    # TASK 3: AI vs Quantum Computing
    elif task == "Task 3 - AI vs Quantum Computing":

        for level in ["low", "medium", "high"]:

            section = extract_section(
                lines,
                rf"^[ \t]*(?:#{{1,6}}[ \t]*)?(?:\*\*)?{level}-criticality\b"
            )

            points = get_numbered_items(section)

            if len(points) != 5:
                raise ResponseValidationError(
                    f"{level.capitalize()}-criticality section "
                    "must contain exactly five numbered points."
                )

    return True
