#  creating class for the storing employees type 1
# class Employee:
#     company = "Microsoft"
#     salary = 120000

# manas = Employee()
# manas.name = "Manas"
# print(manas.name, manas.company, manas.salary)

# varshitha =Employee()
# varshitha.name ="Varshitha"

# print(varshitha.name, varshitha.company, varshitha.salary)

# type2
class Programmers:
    company = "Microsoft"

    def __init__(self, name, salary, age):
        self.name = name
        self.salary = salary
        self.age = age

p = Programmers("Manas", 170000, 21)
r= Programmers("Varshitha", 130000, 21)
print(p.name, p.salary, p.age, p.company)
print(r.name, r.salary, r.age, r.company)