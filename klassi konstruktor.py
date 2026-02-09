"""Constructor exercise."""


class Empty:
    """An empty class without constructor."""


class Person:
    """Represent person with firstname, lastname and age."""

    def __init__(self):
        """Docstrings are annoying."""
        self.firstname = ""
        self.lastname = ""
        self.age = 0


class Student:
    """Represent student with firstname, lastname and age."""

    def __init__(self, firstname, lastname, age):
        """Docstrings are annoying."""
        self.firstname = firstname
        self.lastname = lastname
        self.age = age


if __name__ == '__main__':
    empty = Empty()

    p1 = Person()
    p1.firstname = "Matti"
    p1.lastname = "Finland"
    p1.age = 21

    p2 = Person()
    p2.firstname = "Mind"
    p2.lastname = "Matter"
    p2.age = 99999

    p3 = Person()
    p3.firstname = "Chid"
    p3.lastname = "Chid"
    p3.age = 1

    s1 = Student("Fear", "Hunger", 237)
    s2 = Student("Klei", "Entertainment", 5)
    s3 = Student("IDK", "IDK2", 812)