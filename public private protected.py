class school:
    ''' 1.- when we start a veriable name with _ then it is changed to protected veriable
    it can be acess by this class and subclasses of this class
     2.- private - start the name of variable with __ .
     private variable is acess with _classname__private.'''
    _principal = "m.k jain"
    __ktai_private ="it is a secret file "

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
        cls._principal = new_principal

print(school._principal)
class new_school(school):
    pass
print(new_school._principal)

print(school._school__ktai_private) #we have to place_classname before private variable to acess it.