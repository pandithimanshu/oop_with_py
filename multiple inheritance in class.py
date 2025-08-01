class teachers:
    principal = 'm.k jain'
    def __init__(self,name,class_in_digit,marks):
        self.naam =f'object ka naam hai {name}'
        self._class =f'class hai  {class_in_digit}'
        self.marks = f"bhai eske marks hai {marks}"

    @classmethod
    def new_object(cls,string):
        '''this method used string.split fuction to split a string and store in list
        then we passed this to class to make a new object(instance)
        we passed unwanted value in split function to remove it and get list of itmes after and before it'''
        values_list =string.split("--")
        return cls(values_list[0],values_list[1],values_list[2])

    @classmethod
    def principal_changer(cls,newp):
        cls.principal = newp
    '''classmethod is also used to change class veriables with the help of 
    a object because it returns class of that object in fuction'''
class employes:
    def __init__(self,name,kaam,salary):
        self.name = name
        self.work = kaam
        self.saliry = salary
    def printdetails(self):
        print(f'eska naam hai {self.name} eska kaam {self.work} eski saliry hai {self.saliry}')

    @classmethod
    def new_object_maker(cls,string):
        return cls(*string.split("--"))

    #static method -- this method takes no defualt arguments

    @staticmethod
    def print_happy(str):
        print(f"my name is {str}")


'''now i am using employes and teachers class as inherited in class all_around'''

class all_around(employes,teachers):
    pass

all_around.principal_changer("ram")
print(all_around.principal)
print(teachers.principal)

'''in the above example i used principal_changer method with all around class that is a method 
of teacher class NOTE: it dont change the principal veriable of teachers'''