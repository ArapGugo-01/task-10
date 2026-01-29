from abc import ABC, abstractmethod

# ===== Abstract Base Class =====
class Employee(ABC):
    def __init__(self, first_name, initial, last_name):
        self.first_name = first_name
        self.initial = initial
        self.last_name = last_name

    def get_full_name(self):
        return f"{self.first_name} {self.initial}. {self.last_name}"

    @abstractmethod
    def get_monthly_pay(self):
        pass


# ===== Salary Employee =====
class SalaryEmployee(Employee):
    def __init__(self, first_name, initial, last_name, monthly_salary):
        super().__init__(first_name, initial, last_name)
        self.monthly_salary = monthly_salary

    def get_monthly_pay(self):
        return self.monthly_salary


# ===== Hourly Employee =====
class HourlyEmployee(Employee):
    def __init__(self, first_name, initial, last_name, hours_worked, rate_per_hour):
        super().__init__(first_name, initial, last_name)
        self.hours_worked = hours_worked
        self.rate_per_hour = rate_per_hour

    def get_monthly_pay(self):
        return self.hours_worked * self.rate_per_hour


# ===== Application (Testing Polymorphism) =====
def main():
    emp1 = SalaryEmployee("John", "A", "Kamau", 80000)
    emp2 = HourlyEmployee("Mary", "B", "Wanjiku", 160, 500)

    employees = [emp1, emp2]

    for emp in employees:
        print(emp.get_full_name())
        print(f"Monthly Pay: KES {emp.get_monthly_pay()}")
        print()


if __name__ == "__main__":
    main()