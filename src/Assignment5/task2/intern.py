"""Contains the intern entry."""

from src.Assignment5.task2.employee import Employee


class Intern(Employee):
    """Represents a developer.

    Args:
        Employee (_type_): The parent class.
    """

    def __init__(self, employee_id: int, name: str, salary: float) -> None:
        """Initialize a manager.

        Args:
            employee_id (int): Unique employee id.
            name (str): Employee name.
            position (str): Employee position.
            salary (float): Employee salary.
        """
        super().__init__(
            employee_id,
            name,
            salary,
        )
        self.Position = "Intern"

    def test_application(self) -> None:
        """Tests the application."""
        print("Testing the application.")
