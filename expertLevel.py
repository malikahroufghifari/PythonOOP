# Test Case 7: Bank Account Class
class BankAccount:
    def __init__(self, name):
        self.name = name
        self.balance = 0

    def deposit(self, amount):
        self.balance += amount
        return f"Deposited {amount}. New balance: {self.balance}"

    def withdraw(self, amount):
        if amount > self.balance or amount <= 0:
            return "Invalid withdrawal amount or insufficient funds"
        self.balance -= amount
        return f"Withdrew {amount}. New balance: {self.balance}"


account = BankAccount("Name")
print(account.deposit(1000))
print(account.withdraw(500))
print(account.withdraw(600))


# Test Case 8: Student Class
class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        self.grades.append(grade)
        return f"Grade {grade} added."

    def get_average(self):
        return f"Average grade: {sum(self.grades) / len(self.grades)}"


student = Student("Alice")
print(student.add_grade(90))
print(student.add_grade(80))
print(student.add_grade(70))
print(student.get_average())
