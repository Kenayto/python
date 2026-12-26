from dataclasses import dataclass


@dataclass(frozen=True)
class Student:
    """One student's validated result."""

    name: str
    points: int

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("Student name must not be empty.")
        if not 0 <= self.points <= 100:
            raise ValueError("Points must be between 0 and 100.")
