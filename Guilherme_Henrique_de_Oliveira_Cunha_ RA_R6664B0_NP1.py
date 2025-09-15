# Turma:02/DS2P44
# Walace Cesar Evaristo Ferreira — RA: R853FD6
# Leonardo Martin Bernardi Fischer — RA: H0313J0
# Matheus Gabriel Laver de Quadros — RA: R6702D0
# Gabriel Mendonça da Silva Oliveira — RA: H10BEB1
# Carlos Eduardo de Oliveira — RA: H65JGJ2


# pede cinco numeros inteiros e coloca na lista
numeros = []
for i in range(5):
    while True:
        try:
            num = int(input(f"Digite o {i+1}º número inteiro: "))
            numeros.append(num)
            break
        except ValueError:
            print("Por favor, digite um número inteiro válido.")

# calcula soma, maior, menor e a media
soma = sum(numeros)
maior = max(numeros)
menor = min(numeros)
media = soma / 5

# mostra na tela os resultados
print("\nResultados:")
print(f"Soma dos números: {soma}")
print(f"Maior número: {maior}")
print(f"Menor número: {menor}")
print(f"Média aritmética: {media:.2f}")

input("Pressione Enter para sair...")