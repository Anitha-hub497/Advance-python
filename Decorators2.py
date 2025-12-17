def my_decorator(function):

    def wrapper(*args,**kwargs):
        print("I am decorating your function!")
        function(*args,**kwargs)
    return wrapper

@my_decorator
def hello(person):
    print(f"Hello {person}!")
hello("Mike")
