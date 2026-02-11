def move_zeros(lista):
    resultado = [x for x in lista if x != 0]
    zeros = [0] * lista.count(0)
    return resultado + zeros

lista = [0, 1, 0, 3, 12]
print(move_zeros(lista))  