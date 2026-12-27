nota = int(input("Digite a nota: "))

if nota < 0 or nota > 10:
    print("Nota inválida")
elif nota >= 6:
    print("Aprovado")
else:
    print("Reprovado")