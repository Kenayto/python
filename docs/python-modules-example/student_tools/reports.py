from collections.abc import Sequence

from .calculations import average_points, has_passed
from .models import Student


def build_report(students: Sequence[Student]) -> str:
    """Build a readable report without printing or reading user input."""
    if not students:
        return "No students to report."

    lines = ["Student results:"]
    for student in students:
        status = "passed" if has_passed(student) else "not passed"
        lines.append(f"- {student.name}: {student.points} ({status})")

    lines.append(f"Average: {average_points(students):.1f}")
    return "\n".join(lines)
