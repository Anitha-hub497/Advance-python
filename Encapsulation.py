class Person:
    def __init__(self,name,age,gender):
        self.__name=name
        self.__age=age
        self.__gender=gender
    @property
    def Name(self):
        return self.__name
    @Name.setter
    def Name(self,value):
        if value=="anu":
            self.__name="Default Name"
        else:
            self.__name=value
    @staticmethod
    def mymethod():
        print("Hello World")
Person.mymethod()
p1=Person("Anitha",24,'f')
print(p1.Name)
p1.Name="anu"
print(p1.Name)