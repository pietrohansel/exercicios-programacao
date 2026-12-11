# elegante

"""
def my_decorator(function):

    def wrapper():
        function()

    return wrapper


@my_decorator
def greeting():
    print("Heloo")

greeting()
"""

# simples

"""
def saudacao():
    print("Olá!")

saudacao = meu_decorator(saudacao)
"""


# with arguments


def meu_decorator(function):

    def wrapper(*args, **kwargs):
        result = function(*args, **kwargs)

        return result

    return wrapper


@meu_decorator
def som(a, b):
    return a + b


result = som(20, 30)

print(result)
