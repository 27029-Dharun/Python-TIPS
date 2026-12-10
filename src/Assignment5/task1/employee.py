"""Contains the employee blueprint."""


class Employee:
    """Represents an employee."""

    employee_count: int = 0

    def __init__(self, employee_id: int, name: str, position: str, salary: float) -> None:
        """Initialize the emplyee object.

        Args:
            employee_id (int): Unique employee id.
            name (str): Name of the employee.
            position (str): Position of the epmloyee.
            salary (float): Salary of the employee.
        """
        self.employee_id = employee_id
        self.name = name
        self.position = position
        self.salary = salary
        Employee.employee_count += 1

    @property
    def salary(self) -> float:
        """The property of the salary.

        Returns:
            float: The salary of the employee.
        """
        return self.__salary

    @salary.setter
    def salary(self, salary: float) -> None:
        """The setter for the salary.

        Args:
            salary (float): The salary value to set.
        """
        if salary < 0:
            msg = "Salary can't be negative."
            raise ValueError(msg)

        self.__salary = salary

    def __str__(self) -> str:
        """Return a readable employee representation."""
        return (
            f"Employee("
            f"id={self.employee_id}, "
            f"name='{self.name}', "
            f"position='{self.position}', "
            f"salary={self.salary}"
            f")"
        )


if __name__ == "__main__":
    dharun: Employee = Employee(12, "Dharun", "Developer", 12000)
    print(dharun.salary)
    dharun.salary = 10000
    print(dharun.salary)

    print(dharun)

    arun: Employee = Employee(11, "Arun", "Developer", 12000)
    print("Employee count : ", Employee.employee_count)
