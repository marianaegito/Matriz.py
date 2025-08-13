"""
print ("--- Matriz ---")

Mariz m - linhas (contidade de listas) e n - colunas (quantidade de caracteres)
lista = [1,2,3,4]
matriz = exemplo abaixo



Em python uma matriz pode ser definida como uma lista de listas.
Uma matriz 3x4 (3 linhas e 4 colunas) pode ser criada como uma lista contendo três listas:
cada lista representa uma linha com 4 itens. 

matriz = [[1,2,3,4],
          [5,6,7,8],
          [9,10,11,12]]
print(matriz)


Para acessar uma linha da matriz, informamos o índice da linha.
Para acessar um elemento específico da matriz, é necessário informar o índice de linha e de coluna.

print ("---  Acessando itens da matriz ---")
matriz = [[1,2,3],
          [4,5,6]]
print(matriz[0])
print(matriz[1][0])


Estudar estruturas de dados e ponteiros 
Como criar posições na lista: lista = [] --> RÂ 
lista.append (n) --> colocaria = nulo ou -1 (tipo não veio) e 0 (veio e tiru 0)
Quando você cria uma posição de memória e não preenche, não irá imprimir nada e quando voc~e não cria a posição vai dar erro.
[[1,2,3.""]]
len(lista) = dará a quentidade de linhas.
len(matriz) = dará a quantidade de colunas.


print("--- Atribuindo valor em uma matriz ---")
Podemos alterar o valor de uma célula específica da matriz acessando os índices de linha e coluna

matriz = [[1,2,3],
          [4,5,6]]
matriz [1][2] = 100
print(matriz)
print("-------------------------------")

Exemplo
Preencher uma matriz com entrada do usuário

linhas = int(input("Quantidades de linhas: "))
colunas = int(input("Quantidades de colunas: "))
matriz = []
for i in range(linhas):
    linha = []
    for i in range(colunas):
        n = int(input("Número: "))
        linha.append(n)
    matriz.append(linha)  #insere cada linha na matriz
print(matriz)

print("------------------------------")

Pesquisar como deternima uma quantidade exata de colunas e deixa a linhas para uma quantidade aberta

Exemplo - percorrer linhas da matriz
matriz = [[1,2,3],
          [4.5,6]]
for linha in matriz:
    print(linha) #atalho - imprime cada linha

print("-----------------------------")

Percorrer itens da matriz
matriz = [[1,2,3],
          [4,5,6]]

for linha in matriz:
    for item in linha:
        print(item) #imprime cada item

Percorrer itens acessando os índices da matriz

matriz = [[1,2,3],
          [4,5,6]]

for linha in range(len(matriz)):
    for coluna in range(len(matriz[0])):
        print(matriz[linha][coluna])

print("-----------------------------")

CRUD 
C - Create (inserção), Read, Update (Edições) e Delete 

Exemplo de exibir  matriz em fomato de tabela

matriz = [[1,2,3,4],
          [5,6,7,8],
          [9,10,11,12]]
for linha in range (len(matriz)):
    for coluna in range(len(matriz[0])):
        print(matriz[linha][coluna], end="\t") #para dar tab, um espaço
    print()    #pula 1 linha
"""

