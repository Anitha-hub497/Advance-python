def myfunction(myparameter:int):
    return f"{myparameter+ 10}"


def otherfunction(otherparameter:str):
    print(otherparameter)



    
otherfunction(myfunction(20))

#str--Type-Hinting.py:3: error: Argument 1 to "myfunction" has incompatible type "str"; expected "int"  [arg-type]
# int-->Success: no issues found in 1 source file