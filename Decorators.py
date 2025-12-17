def my_decorator(function):

    def wrapper():
        print("I am decorating your function!")
        function()
    return wrapper

@my_decorator
def hello_world():
    print("Hello World !")
hello_world()
