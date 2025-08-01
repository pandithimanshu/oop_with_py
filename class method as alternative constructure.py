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
    '''classmethod is also used to change object veriables with the help of 
    a object because it returns class of that object in fuction'''


'''In the below example raman--12th--100 is split into raman,12th,100 and stored in a 
list and passed one by one in class(that is teachers) with the help of new_object method that create
 an object raman  in this class '''
raman = teachers.new_object('raman--12th--100')
print(raman.marks)

raman.principal_changer("musa muhavi")

print(teachers.principal) #principal is changed to musa muhavi
