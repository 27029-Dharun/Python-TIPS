"""Demonstrates the usage of inspect."""

import inspect
from collections.abc import Callable
from typing import Any

A_GRADE = 90
B_GRADE = 70
C_GRADE = 60


def calculate_grade(average: float) -> str:
    """Determine a student's grade based on their average marks."""
    if average >= A_GRADE:
        return "A"
    if average >= B_GRADE:
        return "B"
    if average >= C_GRADE:
        return "C"
    return "F"


def analyze_students(students: dict[str, list[int]]) -> dict[str, dict[str, Any]]:
    """Analyze student performance based on examination marks.

    Args:
        students: Dictionary containing student names and their marks.

    Returns:
        A dictionary containing each student's average, grade,
        and pass/fail status.
    """
    results = {}

    for name, marks in students.items():
        total = 0

        for mark in marks:
            if mark >= 0:
                total += mark

        average = total / len(marks) if marks else 0

        grade = calculate_grade(average)

        status = "Pass" if average >= C_GRADE else "Fail"

        results[name] = {
            "average": average,
            "grade": grade,
            "status": status,
        }

    return results


def code_examiner(function: Callable[..., Any]) -> None:
    """Inspect a function's name, documentation, source, and local variables.

    Args:
        function: The function to inspect.
    """
    print("Function Name:")
    print(function.__name__)

    print("Docstring:")
    print(inspect.getdoc(function))

    print("Source Code:")
    print(inspect.getsource(function))

    print("Local Variables:")
    for variable in function.__code__.co_varnames:
        print(variable)


if __name__ == "__main__":
    code_examiner(analyze_students)
