def segundo_maior(lista):
    unico = list(set(lista))
    unico.sort(reverse=True)
    return unico[1] if len(unico) > 1 else None

lista = [5, 1, 9, 3, 7]
print(segundo_maior(lista)) 