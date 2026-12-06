from langchain_text_splitters import RecursiveCharacterTextSplitter,Language
text="""
from datetime import datetime


# 1. Global variables
COMPANY_NAME = "TechNova Solutions"
EMPLOYEE_COUNT = 5


# 2. Normal function
def greet_employee(name):
    return f"Welcome to {COMPANY_NAME}, {name}!"


# 3. Function with multiple parameters
def calculate_salary(basic_salary, bonus, deductions=0):
    return basic_salary + bonus - deductions


# 4. Function returning multiple values
def employee_details(name, age, department):
    return name, age, department


# 5. Recursive function
def factorial(number):
    if number <= 1:
        return 1
    return number * factorial(number - 1)


# 6. Lambda function
calculate_tax = lambda salary: salary * 0.10


# 7. Class with constructor and instance methods
class Employee:

    company = COMPANY_NAME

    def __init__(self, employee_id, name, salary):
        self.employee_id = employee_id
        self.name = name
        self.salary = salary

    def display_details(self):
        print(f"ID: {self.employee_id}")
        print(f"Name: {self.name}")
        print(f"Salary: {self.salary}")

    def annual_salary(self):
        return self.salary * 12

    def give_raise(self, amount):
        self.salary += amount
        return self.salary


# 8. Inheritance
class Developer(Employee):

    def __init__(self, employee_id, name, salary, programming_language):
        super().__init__(employee_id, name, salary)
        self.programming_language = programming_language

    def write_code(self):
        return f"{self.name} writes code using {self.programming_language}"


# 9. Encapsulation
class BankAccount:

    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return self.__balance
        raise ValueError("Deposit must be positive")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            return self.__balance
        raise ValueError("Invalid withdrawal amount")

    def get_balance(self):
        return self.__balance


# 10. Polymorphism
class EmailNotification:

    def send(self, message):
        return f"Email sent: {message}"


class SMSNotification:

    def send(self, message):
        return f"SMS sent: {message}"


# 11. Abstraction
from abc import ABC, abstractmethod


class Payment(ABC):

    @abstractmethod
    def process_payment(self, amount):
        pass


class CreditCardPayment(Payment):

    def process_payment(self, amount):
        return f"Credit card payment of {amount} processed"


class UpiPayment(Payment):

    def process_payment(self, amount):
        return f"UPI payment of {amount} processed"


# 12. Class method and static method
class Calculator:

    @staticmethod
    def add(a, b):
        return a + b

    @classmethod
    def description(cls):
        return f"{cls.__name__} provides mathematical operations"


# 13. Generator function
def generate_employee_ids(start, end):
    for employee_id in range(start, end + 1):
        yield employee_id


# 14. Decorator
def log_execution(function):

    def wrapper(*args, **kwargs):
        print(f"Executing {function.__name__}")
        result = function(*args, **kwargs)
        print("Execution completed")
        return result

    return wrapper


@log_execution
def generate_report():
    return "Employee report generated successfully"


# 15. Main execution
if __name__ == "__main__":

    print(greet_employee("Abhi"))

    print("Salary:", calculate_salary(50000, 10000, 5000))

    print("Factorial:", factorial(5))

    employee = Employee(101, "Rahul", 50000)
    employee.display_details()

    developer = Developer(102, "Arjun", 70000, "Python")
    print(developer.write_code())

    account = BankAccount("Rahul", 10000)
    account.deposit(2000)
    print("Balance:", account.get_balance())

    notifications = [
        EmailNotification(),
        SMSNotification()
    ]

    for notification in notifications:
        print(notification.send("Meeting at 10 AM"))

    payment = UpiPayment()
    print(payment.process_payment(2500))

    print("Addition:", Calculator.add(10, 20))
    print(Calculator.description())

    print("Generated IDs:", list(generate_employee_ids(101, 105)))

    print(generate_report())

    print("Report generated at:", datetime.now())
"""
splitter=RecursiveCharacterTextSplitter.from_language(
    language=Language.PYTHON,
    chunk_size=300,
    chunk_overlap=0
)
chunks=splitter.split_text(text)

print(len(chunks))
print(chunks[1])