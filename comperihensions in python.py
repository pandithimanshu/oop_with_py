#comprehensions in list creation
mylist = [i for i in range(10)]
print(mylist)

# print numbers devisible by 3 in between 10 to 50 with comprehensions
divno = [i for i in range(10,51) if i%3 ==0]
print(divno)

# comprehensions in dictionary
dict1 = {serial_no:f'book no {serial_no}' for serial_no in range(20)}
print(dict1)

#comprehensions to interchange key and values
dict1 = {serial:book for book,serial in dict1.items()}
print(dict1)

# comprehensions to create sets
set1 = {i for i in ["ram",'ram',"ram","karan","anjun","anjul"]}
print(set1)

#comprehensions as generators
gen = (i for i in range(10,21))
print(type(gen))
print(gen.__next__())
print((gen.__next__()))
print((gen.__next__()))

for i in gen:
    print(i)