class Employee:
    def __init__(self,Employee_name,Basic_salary):
        self.Employee_name=Employee_name
        self.Basic_salary=Basic_salary
    def calculate_salary(self):
        return self.Basic_salary
class Developer(Employee):
    def calculate_salary(self):
        return self.Basic_salary+(self.Basic_salary*0.2)
class Manager(Employee):
    def calculate_salary(self):
        return self.Basic_salary+(self.Basic_salary*0.3)
class Intern(Employee):
    def calculate_salary(self):
        return self.Basic_salary+2000
d=Developer("Person1",50000)
m=Manager("Person2",100000)
i=Intern("Person3",15000)
employee=[d,m,i]
for emp in employee:
    print(f"{emp.Employee_name} Total Salary: {emp.calculate_salary():.1f}")

