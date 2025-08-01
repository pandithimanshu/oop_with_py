class school:
    principal = "m.k jain"

    def __init__(self):
        self.name = 'naam in school init'
        self.kaksa = 'kaksa in school init'
        self.marks_in_maths = 'marks in school init'
    # arguments given to a class is always handle with init function that is present inside that class

    def details(self):
        print(f'name is {self.name}. class is {self.kaksa} and marks is {self.marks_in_maths}')

    @classmethod
    def change_in_class(cls,new_principal):
        cls.principal = new_principal



class new(school):
    def __init__(self):
        super().__init__()
        ''' with the help of supur we can use
         instance veriables and methods of overriding method'''
        self.name = "i am in new init"
o = new()
# print(o.kaksa) these two lines shows error because we overwrited it
print(o.kaksa)
print(o.name)