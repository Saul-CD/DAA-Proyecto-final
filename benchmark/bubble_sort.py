def bubble_sort(lista: list[int]) -> None:
    n: int = len(lista)
    hubo_cambio: bool = True
    ya_ordenados: int = 0

    while hubo_cambio:
        hubo_cambio = False

        for idx in range(0, n - ya_ordenados - 1):
            if lista[idx] > lista[idx + 1]:
                lista[idx], lista[idx + 1] = (lista[idx + 1], lista[idx])
                hubo_cambio = True

        ya_ordenados += 1
