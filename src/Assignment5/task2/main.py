"""Main file with all employee initialization."""

from src.Assignment5.task2.developer import Developer
from src.Assignment5.task2.intern import Intern
from src.Assignment5.task2.manager import Manager


def initialize_object() -> None:
    """Initialize the object."""
    developer = Developer(120, "Ram", 22000)
    manager = Manager(101, "Arun", 50000)
    intern = Intern(142, "Dharun", 10000)

    developer.develop_project()
    print("Developer salary: ", developer.salary)
    manager.increment_salary(developer)
    print("Developer salary: ", developer.salary)

    intern.test_application()


if __name__ == "__main__":
    initialize_object()
