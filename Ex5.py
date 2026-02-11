def pesquisa_linear(lista, alvo):
    for i in range(len(lista)):
        if lista[i] == alvo:
            return i
    return -1

lista = [3, 7, 1, 9, 5]
print(pesquisa_linear(lista, 9)) 