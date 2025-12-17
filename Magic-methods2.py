class Vector:
    def __init__(self,X,Y):
        self.X=X
        self.Y=Y
    def __add__(self,other):
        return Vector (self.X+other.X,self.Y+other.Y)
    def __repr__(self):
        return f"X:{self.X},Y:{self.Y}"
    

v1=Vector(10,20)
v2=Vector(50,60)
v3=v1+v2
#print(v3.X)
#print(v3.Y)
print(v3)