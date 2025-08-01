class school:
    principal = "m.k jain"

    def __init__(self, naam, kaksa, marks):
        self.name = naam
        self.kaksa = kaksa
        self.marks_in_maths = marks
    # arguments given to a class is always handle with init function that is present inside that class

    def details(self):
        print(f'name is {self.name}. class is {self.kaksa} and marks is {self.marks_in_maths}')

    #with the help of classmethod i can change class instance(variable) by calling object instance
    # view use of this in line 30 to 35
    @classmethod
    def change_in_class(cls,new_principal):
        cls.principal = new_principal


first = school("ram", 1, 10)
secound = school("kamal", 2, 20)
third = school("himanshu", 3, 45)

print(f'naam hai {first.name} class hai {first.kaksa} marks hai {first.marks_in_maths}')
print(secound.kaksa)

# use of details function of school class to print details of any objects
first.details()
secound.details()

#change value of class instance using object of that class
#class method makes a fuction that changes principal value and it is done with class or object
first.change_in_class("ashok kumar verma")
print(first.principal)
# value of class school is changed due to change in class fuction of school class
print(school.principal)