# Create the logging_decorator() function 👇
def logging_decorator(function):
    def wrapper_function(*args, **kwargs):
        print(f"{function.__name__}\nargs:{str(args)}\nreturn value:{function()}")
    
    return wrapper_function


# Use the decorator 👇
@logging_decorator
def absolution(*args, **kwargs):
    return "banana"

absolution("apple", "orange")