class Student():
    def __init__(self):
        print("Welcome")
s=Student()
#--
class Student():
    def __init__(self,a):
        self.name=a
        print("Welcome " + a)
s=Student('yuvashree')
#--
class Student():
    def __init__(self,a):
        self.name=a
        print("Welcome " + a)
    def display(self):
        print(self.name)
s=Student('yuvashree')  #init call
s.display()
#--
class Student():
    def __init__(self,name,sid):
        self.name=name
        self.sid=sid
        print("Welcome " + name)
    def display(self):
        print(f"Name:{self.name} ID:{self.sid}")
s=Student('yuvashree',126)  #init call
s1=Student('yal',125)
s.display()
s1.display()


