from collections.abc import Sequence

from .models import Student


def average_points(students: Sequence[Student]) -> float:
    """Return the average score; reject an empty collection."""
    if not students:
        raise ValueError("At least one student is required.")
    return sum(student.points for student in students) / len(students)


def has_passed(student: Student, threshold: int = 50) -> bool:
    """Return whether the student reached the passing threshold."""
    return student.points >= threshold
