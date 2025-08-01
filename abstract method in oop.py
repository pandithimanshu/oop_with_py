from abc import ABC,abstractmethod
class all_shapes(ABC):
    var = "it is valiable of class all_shapes"
    @abstractmethod
    def dimensions(self,len,breath):
        return f'lenght is {len} and the breath is {breath}'
    #it is issential method every class have to used this method

class square(all_shapes):
    def __init__(self,len,bre):
        self.lenght = len
        self.breath = bre
    def dimensions(self):
        a =f'{self.lenght} and {self.breath}'
        return a
sq1 = square("25 cm","10 cm")
sq2 = square('34cm','55cm')

print(sq1.dimensions())