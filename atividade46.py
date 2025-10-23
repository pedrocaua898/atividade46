# Sistema de Avaliação Contínua
# Permita que o usuário digite notas enquanto desejar (perguntando se quer continuar).
# Ao final, exiba a média geral e quantas notas foram informadas.

contador = 0
somar = 0

while True:
    nota = float(input("Insira sua nota: "))
    somar += nota
    contador += 1

    continuar = input("Deseja continuar a inserir notas? (S/N): ")
    if continuar != "S":
        break

media = somar / contador
print(f"\nForam informadas {contador} notas.")
print(f"A média geral é: {media:.2f}")
