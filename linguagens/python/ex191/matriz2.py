notas = [
         [5, 4, 3],
         [6, 3, 3],
         [3, 4, 5]
         ]

cont = soma = 0

for i in range(len(notas)): # percorre as linhas da matriz
    for j in range(len(notas[i])): # percorre as colunas da matriz
        soma += notas[i][j]  # i = linha, j = coluna
        cont += 1

print(soma)
print(notas[0][0])