class EmployeeSalary:
    hourly_payment = 400

    def __init__(self, name=None, hours=0, rest_days=0, email=None):
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email

    @classmethod
    def get_hours(cls, name, hours, rest_days, email):
        if hours == None:
            hours = (7 - rest_days) * 8

        return cls(name, hours, rest_days, email)

    @classmethod
    def get_email(cls, name, hours, rest_days, email):
        if email == None:
            email = f"{name}@email.com"

        return cls(name, hours, rest_days, email)

    @classmethod
    def set_hourly_payment(cls, new_hourly_payment):
        cls.hourly_payment = new_hourly_payment

    def salary(self):
        return self.hours * self.hourly_payment


employee_1 = EmployeeSalary("Alex", 5, 1, "abc@qa.qa")
print(employee_1.salary())

employee_2 = EmployeeSalary.get_hours("Alex", None, 5, "aaa@qa.qa")
print(employee_2.salary())

employee_3 = EmployeeSalary.get_email("Alex", 3, 1, None)
print(employee_3.email)
