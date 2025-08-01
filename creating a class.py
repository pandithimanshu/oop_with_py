class students():

    pass
rama = students()
rama.naam= "rama"
students.naam= "bimla"
print(f'bhai ye students.name hai {students.naam}')
print(f'bhai ye rama.name hai {rama.naam}')
print(rama.naam)


''' bhaiyo yha pr hm dekh skte hai ki rama.naam aur students.naam alg alg hai
rama.naam rama naam ki object ka veriable hai yani ki rama instance ka veriabe
but students.naam students class ka veriable hai
agr rama.naam isinstance veriable na hota to rama.naam call krne pr students.naam yaniki
class veriable aata jesa ki aap niche dekh skte hai '''


class bache():

    pass
rama = bache()
bache.naam= "bimla"
print(f'bhai ye students.name hai {bache.naam}')
print(f'bhai ye rama.name hai {rama.naam}') # ab rama.name ne bhi class veriable se eski value le li

#now we introduce with already created class veriable and fuctions inside a class in creating a class2
