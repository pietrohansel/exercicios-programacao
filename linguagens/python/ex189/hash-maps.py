aluno = {"nome": "José",
          "idade": 24,
          "cidade": "BH"}

print(aluno["nome"])

aluno["nome"] = "Pietro"
print(aluno["nome"])

if "nome" in aluno:
    print("Existe")

else:
    print("Não existe")