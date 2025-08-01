class detailswala():
    def __init__(self,name,gaam):
        self.name= name
        self.gaam= gaam
class school():
    def __init__(self,name,kaam):
        self.name= name
        self.kaam= kaam

import inspect
print(inspect.getmembers(school))