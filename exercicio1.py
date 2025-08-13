"""
print("---- Exercício 1 ----")
Preencha uma matriz 3x5 com númreros inteiros informados pelo úsuario e exiba a matriz.

matriz = []
for i in range(3):
    linha = []
    for j in range(5):
        valor= int(input(f"Digite um número para posição [{i}] [{j}]: "))
        linha.append(valor)
    matriz.append(linha)

#exibir matriz
print("\nMatriz 3x5: ")
for linha in matriz:
    for valor in linha:
        print(valor, end="\t")
    print()

print("---- Exercício 2 ----")
Solicite ao úsuario 12 valores e armazene em uma matriz 3x4 e exiba a matriz. A seguir, troque todos os elementos da matriz que sejam maiores do que 100 pelo zero e exiba a matriz novamente.

#Criar matriz vazia
matriz = []

#Entrada de dados
print("Digite 12 inteiros para preencher uma matriz 3x4: ")
for i in range(3):
    linha = []
    for j in range(4):
        valor = int(input(f"Digite o valor para a posição[{i}] [{j}]: "))
        linha.append(valor)
    matriz.append(linha)

#Exibir matriz original
print("\nMatriz 3x4: ")
for linha in matriz:
    for valor in linha:
        print(valor, end="\t")
    print()

#Substituir valores > 100 por 0
for i in range(3):
    for j in range(4):
        if matriz [i][j] > 100:
            matriz [i][j] = 0

#Exibir matriz modificada
print("\nMatriz após substituir valores maiores que 100 por 0: ")
for linha in matriz:
    for valor in linha:
        print(valor, end="\t")
    print()

print("---- Exercício 3 ----")
Preencha uma matriz 5x5 com números aleatórios e exiba a matriz. A seguir calcule p somatório dos elementos da diagonal principal da matriz.

matriz = []
for i in range(5):
    linha = []
    for j in range(5):
        valor= int(input(f"Digite um valor para a posição [{i}] [{j}]: "))
        linha.append(valor)
    matriz.append(linha)

#exibir matriz
print("\nMatriz 5x5: ")
for linha in matriz:
    for valor in linha:
        print(valor, end="\t")
    print()

# Calcular o somatório dos elementos da diagonal principal
soma_diagonal = 0
for i in range(5):
    soma_diagonal += matriz[i][i]

print(f"\nSomatório dos elementos da diagonal principal: {soma_diagonal}")

print("---- Exercíxio 4 ----")
# Preencha uma matriz 5x5 com números aleatórios e exiba a matriz. A seguir, informe o menor elemento da matriz.

matriz = []
for i in range(5):
    linha = []
    for j in range(5):
        valor= int(input(f"Digite um valor para a posição [{i}] [{j}]: "))
        linha.append(valor)
    matriz.append(linha)

#exibir matriz
print("\nMatriz 5x5: ")
for linha in matriz:
    for valor in linha:
        print(valor, end="\t")
    print()

# Encontrar o menor elemento da matriz
menor_elemento = matriz[0][0]  # Inicializa com o primeiro valor da matriz
for i in range(5):
    for j in range(5):
        if matriz[i][j] < menor_elemento:
            menor_elemento = matriz[i][j]

# Exibir o menor elemento
print(f"\nO menor elemento da matriz é: {menor_elemento}")
"""

print("---- Exercício 5 ----")
# Peencha uma matriz 5x4 com números informados pelo usuário e exiba a matriz. Em seguida, solicite um número e faça uma busca na matriz por esse número, informando a posição onde ele se encontra (índice da linha e índice da coluna). Se o número aparecer mais de uma vez na matriz, exiba todas as posições onde ele foi encontrado.

matriz = []
for i in range(5):
    linha = []
    for j in range(4):
        valor= int(input(f"Digite um valor para a posição [{i}] [{j}]: "))
        linha.append(valor)
    matriz.append(linha)

#exibir matriz
print("\nMatriz 5x5: ")
for linha in matriz:
    for valor in linha:
        print(valor, end="\t")
    print()

# Solicitar um número para busca
numero_busca = int(input("\nDigite um número para buscar na matriz: "))

# Fazer a busca e armazenar as posições encontradas
encontrado = False
for i in range(5):
    for j in range(4):
        if matriz[i][j] == numero_busca:
            if not encontrado:
                print(f"\nO número {numero_busca} foi encontrado nas seguintes posições:")
            print(f"Posição [{i}][{j}]")
            encontrado = True

# Caso o número não seja encontrado
if not encontrado:
    print(f"\nO número {numero_busca} não foi encontrado na matriz.")




