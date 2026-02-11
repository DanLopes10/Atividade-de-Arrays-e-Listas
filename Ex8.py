def remove_duplicados(lista):
    vistos = set()
    resultado = []
    for num in lista:
        if num not in vistos:
            vistos.add(num)
            resultado.append(num)
    return resultado

lista = [4, 2, 9, 4, 3, 2, 8]
print(remove_duplicados(lista))  