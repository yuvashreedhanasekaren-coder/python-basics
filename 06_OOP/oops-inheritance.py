#1.SINGLE
'''class father:               #base class
    def house(self):
        print("Ranipet house")

class son(father):           #dervied class
    def car(self):
        print("BMW car")

s=son()
s.house()
s.car()'''


#2.MULTIPLE
'''class grandfather:
    def land(self):
        print("Apartment")

class father(grandfather):               
    def house(self):
        print("Ranipet house")

class son(father):       
    def car(self):
        print("BMW car")

s=son()
s.land()
s.house()
s.car()'''


#3.MULTI LEVEL
'''class father:               
    def house(self):
        print("Ranipet house")

class mother:
    def gold(self):
        print("250 gram of gold")

class son(father,mother):       
    def car(self):
        print("BMW car")

s=son()
s.house()
s.gold()
s.car()'''


#4.HIERARCHY
'''class father:
    def house(self):
        print("Ranipet house")
    def fatherland(self):
        print("Father land")

class son1(father):
    def car(self):
        print("BMW car")

class son2(father):
    def bike(self):
        print("KTM bike")

class son3(father):
    def land(self):
        print("Chennai house")

s1=son1()
s1.house()
s1.fatherland()
s1.car()
s1.bike()
s1.land()'''

