# Exercise 2: Student Class


class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        if 0 <= grade <= 100:
            self.grades.append(grade)
        else:
            raise ValueError(
                "Grade must be 0-100"
            )

    def average(self):
        if not self.grades:
            return 0
        return (
            sum(self.grades)
            / len(self.grades)
        )

    def highest(self):
        if not self.grades:
            return 0
        return max(self.grades)

    def __str__(self):
        avg = self.average()
        return (
            f"{self.name}: "
            f"avg={avg:.1f}"
        )


# Tests
s = Student("Alice")
s.add_grade(85)
s.add_grade(92)
s.add_grade(78)
print(s)
print(f"Highest: {s.highest()}")
