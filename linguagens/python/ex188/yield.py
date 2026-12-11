def numeros():
    yield 10
    yield 20
    yield 30

generator = numeros()
print(next(generator))
print(next(generator))
print(next(generator))