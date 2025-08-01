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




harry = employes.new_object_maker("harry--programmer--23")

print(harry.saliry)

'''inheritance means to use all funtions(methods) and veriables of a class and you can also add more 
functions and veriables in new class '''

class pro_employes(employes):
    pass

# now i can use all the methods of employes in pro_employes
# note that pro_employes don't have any method but i used new_object_maker that is inherited from employes
rama=pro_employes.new_object_maker("rama--python programmer--56")
print(rama.work)