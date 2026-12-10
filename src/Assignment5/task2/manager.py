"""Represents a manager blueprint."""

from src.Assignment5.task2.employee import Employee


class Manager(Employee):
    """A manager entry.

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
        self.Position = "Manager"

    def increment_salary(self, employee: Employee) -> None:
        """Increments the salary by 15 %.

        Args:
            employee (Employee): The employee entry to increment the salary.
        """
        increment = employee.salary * 0.25
        employee.salary += increment
        print("Incremented salary.")
