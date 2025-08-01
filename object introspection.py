
class detailswala():
    def __init__(self,name,gaam):
        self.name= name
        self.gaam= gaam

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

#-------------------  type   -------------------------
print(type(387383))
print(type(detailswala))
print(type('jkskaka'))
print(type(478+949))

# ------------------------- id -----------------------
print(id(detailswala))
print(id(4384848489))
print(id(4874848484))
print(id("kskddk"))


# ----------------- dir ---------------------------

print(dir(detailswala))
print(dir(484884))
print(dir("ddklkldkldk"))
print(dir({"kdkd":"djkkd"}))
print(dir([4884,387338,373]))
