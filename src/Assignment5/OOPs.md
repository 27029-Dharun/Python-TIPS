# Object-Oriented Programming (OOP) in Python - Complete Revision Notes

## Table of Contents

1. Introduction to OOP
2. Why OOP?
3. Class and Object
4. Everything is an Object in Python
5. Attributes
6. Constructor (`__init__`)
7. Understanding `self`
8. Instance Variables
9. Instance Methods
10. Class Variables
11. Class Methods
12. Static Methods
13. Four Pillars of OOP
14. Encapsulation
15. Properties (`@property`)
16. Abstraction
17. Inheritance
18. Types of Inheritance
19. `super()`
20. Method Overriding
21. Polymorphism
22. Duck Typing
23. Method Resolution Order (MRO)
24. Magic Methods
25. Composition
26. Dataclasses
27. Object Lifecycle
28. Everything Inherits from `object`
29. Complete Employee Example
30. Quick Revision Sheet

---

# 1. Introduction to OOP

Object-Oriented Programming (OOP) is a programming paradigm that organizes programs around **objects** rather than functions and data separately.

An object combines:

- Data (Attributes)
- Behavior (Methods)

into a single unit.

Example:

```python
class Employee:
    pass
```

---

# 2. Why OOP?

Without OOP:

```python
name = "Dharun"
age = 24
salary = 50000
```

Data becomes scattered as applications grow.

OOP provides:

- Better code organization
- Reusability
- Maintainability
- Scalability
- Encapsulation of data and behavior

---

# 3. Class and Object

## Class

A class is a blueprint.

```python
class Employee:
    pass
```

A class describes what an object should contain.

---

## Object

An object is an instance of a class.

```python
emp1 = Employee()
emp2 = Employee()
```

Each object gets its own memory.

---

# 4. Everything is an Object in Python

```python
num = 10
```

```python
print(type(num))
```

Output:

```python
<class 'int'>
```

Examples:

```python
10
10.5
"Hello"
[1, 2, 3]
{"name": "Dharun"}
```

All of them are objects.

---

# 5. Attributes

Attributes store object data.

```python
class Employee:
    pass

emp = Employee()

emp.name = "Dharun"
emp.age = 24
```

Access:

```python
print(emp.name)
```

---

# 6. Constructor (`__init__`)

A constructor initializes object data.

```python
class Employee:

    def __init__(self, name):
        self.name = name
```

Creating an object:

```python
emp = Employee("Dharun")
```

Internally:

```python
Employee.__init__(emp, "Dharun")
```

---

# 7. Understanding `self`

`self` represents the current object.

Example:

```python
class Employee:

    def __init__(self, name):
        self.name = name
```

When:

```python
emp = Employee("Dharun")
```

Python executes:

```python
Employee.__init__(emp, "Dharun")
```

Therefore:

```python
self == emp
```

---

# 8. Instance Variables

Variables unique to each object.

```python
class Employee:

    def __init__(self, name):
        self.name = name
```

```python
emp1 = Employee("Dharun")
emp2 = Employee("Rahul")
```

Memory:

```text
emp1.name -> Dharun
emp2.name -> Rahul
```

Each object has its own value.

---

# 9. Instance Methods

Methods that operate on instance data.

```python
class Employee:

    def __init__(self, name):
        self.name = name

    def display(self):
        print(self.name)
```

Usage:

```python
emp.display()
```

---

# 10. Class Variables

Shared among all objects.

```python
class Employee:

    company = "Microsoft"
```

Usage:

```python
Employee.company
```

All objects share this variable.

---

# 11. Class Methods

Work on class data.

```python
class Employee:

    company = "Microsoft"

    @classmethod
    def get_company(cls):
        return cls.company
```

Usage:

```python
Employee.get_company()
```

---

## Difference Between `self` and `cls`

| self | cls |
| -------- | -------- |
| Refers to object | Refers to class |
| Used in instance methods | Used in class methods |
| Accesses object data | Accesses class data |

---

# 12. Static Methods

Utility methods.

```python
class Calculator:

    @staticmethod
    def add(a, b):
        return a + b
```

Usage:

```python
Calculator.add(10, 20)
```

---

## Method Comparison

| Method Type | First Argument | Access Object Data | Access Class Data |
| ------------ | --------------- | ------------------- | ------------------ |
| Instance Method | self | Yes | Yes |
| Class Method | cls | No | Yes |
| Static Method | None | No | No |

---

# 13. Four Pillars of OOP

1. Encapsulation
2. Abstraction
3. Inheritance
4. Polymorphism

These are the foundation of OOP.

---

# 14. Encapsulation

## Definition

Encapsulation means combining data and methods into one unit and controlling access to data.

Example:

```python
class BankAccount:

    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
```

---

## Protected Attribute

```python
_salary
```

Convention only.

Means:

```text
Internal use.
```

---

## Private Attribute

```python
__salary
```

Python performs name mangling.

```python
_Employee__salary
```

Internally:

```python
self.__salary = 50000
```

becomes

```python
self._Employee__salary = 50000
```

---

# 15. Properties (`@property`)

Properties allow controlled access to attributes.

## Getter

```python
@property
def salary(self):
    return self.__salary
```

Usage:

```python
print(employee.salary)
```

---

## Setter

```python
@salary.setter
def salary(self, value):

    if value < 0:
        raise ValueError(
            "Salary cannot be negative."
        )

    self.__salary = value
```

Usage:

```python
employee.salary = 50000
```

---

## Why Properties?

To perform validation.

Bad:

```python
employee.salary = -1000
```

Good:

```python
if value < 0:
    raise ValueError
```

---

# 16. Abstraction

## Definition

Hide implementation details and expose only required functionality.

Example:

```python
class CoffeeMachine:

    def make_coffee(self):
        self.__heat_water()
        self.__mix_coffee()

    def __heat_water(self):
        print("Heating Water")

    def __mix_coffee(self):
        print("Mixing Coffee")
```

Usage:

```python
machine.make_coffee()
```

User does not need to know internal implementation.

---

# 17. Inheritance

## Definition

Inheritance allows a class to reuse another class's functionality.

Parent Class:

```python
class Animal:

    def eat(self):
        print("Eating")
```

Child Class:

```python
class Dog(Animal):
    pass
```

Usage:

```python
dog = Dog()
dog.eat()
```

---

# 18. Types of Inheritance

## Single Inheritance

```text
Animal
   |
 Dog
```

---

## Multilevel Inheritance

```text
Animal
   |
 Mammal
   |
 Dog
```

---

## Multiple Inheritance

```text
A      B
 \    /
   C
```

---

## Hierarchical Inheritance

```text
      Animal
      /    \
    Dog    Cat
```

---

# 19. super()

Used to call parent functionality.

```python
class Animal:

    def __init__(self):
        print("Animal Created")
```

```python
class Dog(Animal):

    def __init__(self):
        super().__init__()
        print("Dog Created")
```

Output:

```text
Animal Created
Dog Created
```

---

# 20. Method Overriding

Child class replaces parent implementation.

```python
class Animal:

    def sound(self):
        print("Animal Sound")
```

```python
class Dog(Animal):

    def sound(self):
        print("Bark")
```

Usage:

```python
Dog().sound()
```

Output:

```text
Bark
```

---

# 21. Polymorphism

Meaning:

> One interface, many implementations

```python
class Dog:

    def sound(self):
        print("Bark")
```

```python
class Cat:

    def sound(self):
        print("Meow")
```

```python
animals = [Dog(), Cat()]
```

```python
for animal in animals:
    animal.sound()
```

Output:

```text
Bark
Meow
```

---

# 22. Duck Typing

Python focuses on behavior rather than type.

```python
class Duck:

    def speak(self):
        print("Quack")
```

```python
class Human:

    def speak(self):
        print("Hello")
```

```python
def make_sound(obj):
    obj.speak()
```

Works for both.

---

# 23. Method Resolution Order (MRO)

Determines method lookup order.

```python
class A:
    pass

class B(A):
    pass

class C(A):
    pass

class D(B, C):
    pass
```

Check:

```python
print(D.mro())
```

Output:

```python
[D, B, C, A, object]
```

---

# 24. Magic Methods (Dunder Methods)

Methods with double underscores.

---

## `__init__`

Constructor.

```python
def __init__(self):
    pass
```

---

## `__str__`

User-friendly representation.

```python
def __str__(self):
    return "Employee"
```

Used by:

```python
print(obj)
```

---

## `__repr__`

Developer representation.

```python
def __repr__(self):
    return f"Employee({self.name})"
```

---

## `__len__`

Used with:

```python
len(obj)
```

Example:

```python
def __len__(self):
    return 5
```

---

## `__eq__`

Used with:

```python
obj1 == obj2
```

Example:

```python
def __eq__(self, other):
    return self.id == other.id
```

---

# 25. Composition

Represents a HAS-A relationship.

```python
class Engine:
    pass
```

```python
class Car:

    def __init__(self):
        self.engine = Engine()
```

Relationship:

```text
Car HAS-A Engine
```

---

# 26. Dataclasses

Reduce boilerplate code.

Traditional:

```python
class Employee:

    def __init__(self, name, age):
        self.name = name
        self.age = age
```

Dataclass:

```python
from dataclasses import dataclass

@dataclass
class Employee:
    name: str
    age: int
```

Auto-generates:

- `__init__`
- `__repr__`
- `__eq__`

---

# 27. Object Lifecycle

Object creation flow:

```python
employee = Employee()
```

Python internally performs:

```text
1. __new__()
    ↓
2. Object Created
    ↓
3. __init__()
    ↓
4. Object Ready
```

---

# 28. Everything Inherits from `object`

```python
class Employee:
    pass
```

Internally:

```python
class Employee(object):
    pass
```

All classes ultimately inherit from:

```python
object
```

---

# 29. Complete Employee Example

```python
class Employee:

    employee_count = 0

    def __init__(
        self,
        employee_id,
        name,
        position,
        salary,
    ):
        self.employee_id = employee_id
        self.name = name
        self.position = position

        self.salary = salary

        Employee.employee_count += 1

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, value):

        if value < 0:
            raise ValueError(
                "Salary cannot be negative."
            )

        self.__salary = value

    def __str__(self):

        return (
            f"Employee("
            f"id={self.employee_id}, "
            f"name={self.name}, "
            f"position={self.position}, "
            f"salary={self.salary}"
            f")"
        )

    @classmethod
    def get_employee_count(cls):
        return cls.employee_count
```

Concepts used:

- Class
- Object
- Constructor
- Encapsulation
- Private Attributes
- Properties
- Setters
- Instance Methods
- Class Variables
- Class Methods
- Magic Methods

---

# 30. Quick Revision Sheet

```text
CLASS
    Blueprint for objects

OBJECT
    Instance of a class

SELF
    Reference to current object

CONSTRUCTOR (__init__)
    Initializes object data

INSTANCE VARIABLE
    Unique to each object

CLASS VARIABLE
    Shared across all objects

INSTANCE METHOD
    Works on object data

CLASS METHOD
    Works on class data

STATIC METHOD
    Utility function

ENCAPSULATION
    Bundle data and methods

ABSTRACTION
    Hide implementation details

INHERITANCE
    Reuse parent functionality

POLYMORPHISM
    One interface, many forms

OVERRIDING
    Child method replaces parent method

DUCK TYPING
    Behavior matters, not actual type

SUPER
    Access parent functionality

COMPOSITION
    HAS-A relationship

MRO
    Method lookup order

MAGIC METHODS
    __init__, __str__, __repr__, __eq__, __len__

PROPERTY
    Controlled attribute access

DATACLASS
    Automatically generates boilerplate code

OBJECT LIFECYCLE
    __new__ → __init__ → Ready
```
