conjunto1 = {1, 2, 3, 4, 0}
conjunto2 = {5, 6, 7, 8, 0}

uniao = conjunto1 | conjunto2
print(uniao)

intersecao = conjunto1 & conjunto2
print(intersecao)

diferenca = conjunto1 - conjunto2
print(diferenca) #elementos que existem em A, mas não em B.

diferenca_simetrica = conjunto1 ^ conjunto2
print(diferenca_simetrica) # Retorna os elementos que estão em um conjunto ou no outro, mas não nos dois.


