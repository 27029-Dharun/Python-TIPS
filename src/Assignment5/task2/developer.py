"""Contains the developer entry."""

from src.Assignment5.task2.employee import Employee


class Developer(Employee):
    """Represents a developer.

    Args:
        Employee (_type_): The parent class.
    """

    def __init__(self, employee_id: int, name: str, salary: float) -> None:
        """Initialize a manager.

        Args:
            employee_id (int): Unique employee id.
            name (str): Employee name.
            salary (float): Employee salary.
        """
        super().__init__(
            employee_id,
            name,
            salary,
        )
        self.Position = "Developer"

    def develop_project(self) -> None:
        """Develops the project assigned."""
        print("Developing project")
