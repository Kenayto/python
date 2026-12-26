from student_tools.models import Student
from student_tools.reports import build_report


def main() -> None:
    students = [
        Student("Anna", 92),
        Student("Peter", 67),
        Student("Lucia", 84),
    ]
    print(build_report(students))


if __name__ == "__main__":
    main()
