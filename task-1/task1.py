import csv
# 1. Custom Exception
class InvalidSalaryError(Exception):
    pass

# 2. Bonus function with *args and **kwargs
def bonus(salary, rate=0.1, *extras, **options):
    total = (salary * rate) + sum(extras)
    if "cap" in options and options["cap"] is not None:
        return min(total, options["cap"])
    return total

# 3. Employee and Manager Classes
class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Employee: {self.name}, Salary: {self.salary}"

class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return f"Manager: {self.name}, Salary: {self.salary}, Team Size: {self.team_size}"

# Load employee data from employees.csv
employees = []
with open("employees.csv", mode="r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        row["id"] = int(row["id"])
        row["salary"] = int(row["salary"])
        employees.append(row)

# 4. List comprehension: names with salary above 50000
above_50000 = [emp["name"] for emp in employees if emp["salary"] > 50000]
print(f"Above 50000: {above_50000}")

# 5. filter and map with lambda
chennai_employees = list(filter(lambda emp: emp["city"] == "Chennai", employees))
chennai_names = [emp["name"] for emp in chennai_employees]
chennai_raised_salaries = list(
    map(lambda emp: round(emp["salary"] * 1.10, 2), chennai_employees)
)
print(f"Chennai: {chennai_names}")

# 6. Custom exception handling with try / except / finally
try:
    invalid_emp = Employee("TestUser", -500)
except InvalidSalaryError as e:
    print(f"Error: {e}")
finally:
    print("Transaction finished")

# 7. For loop with continue
sample_salaries = [30000, 0, 45000, 90000, 75000]
for sal in sample_salaries:
    if sal == 0:
        continue
    if sal > 85000:
        break 