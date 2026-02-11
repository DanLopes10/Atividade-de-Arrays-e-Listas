def intersecao(lista1, lista2):
    return [x for x in lista1 if x in lista2]

lista1 = [1, 3, 5, 7, 9]
lista2 = [3, 4, 5, 6, 9]
print(intersecao(lista1, lista2))  