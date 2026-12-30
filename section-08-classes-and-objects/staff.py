class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def pay(self):
        return self.salary


class Manager(Employee):
    def pay(self):
        return self.salary + 500


class Cook(Employee):
    def __init__(self, name, salary, extra_hours):
        super().__init__(name, salary)
        self.extra_hours = extra_hours

    def pay(self):
        return self.salary + 20 * self.extra_hours


emma = Employee("Emma", 2000)
jack = Manager("Jack", 3000)
olivia = Cook("Olivia", 2200, 10)

print(emma.name, emma.pay())
print(jack.name, jack.pay())
print(olivia.name, olivia.pay())
print(isinstance(jack, Employee))
