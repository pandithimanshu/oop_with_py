
class detailswala():
    def __init__(self,name,gaam):
        self.name= name
        self.gaam= gaam
        # self.email = f'{self.name}@{self.gaam}'


    @property
    def email(self):
        return f"{self.name}@{self.gaam}.com"

    # this method is exausted when you want to assign a new value to email
    @email.setter
    def email(self,new_email):
        self.name = new_email.split("@")[0]
        vi = new_email.split("@")[1]
        self.gaam= vi.split(".")[0]

     #this method is exausted when you want to delet the email and type del
    @email.deleter
    def email(self):
        self.name = None
        self.gaam = None
    #when del email is executed and email is called then these new values are used




no1= detailswala("raman",'naunangli')
print(no1.email)
no1.name ='karan'
print(no1.name)
print(no1.email)

no1.email= 'ajkaakk@ajk.com'
print(no1.email)
del no1.email
print(no1.email)