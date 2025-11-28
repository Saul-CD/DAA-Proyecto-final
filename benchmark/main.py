from random import randint
from time import time

from bogo_sort import bogo_sort
from bubble_sort import bubble_sort
from merge_sort import merge_sort
from selection_sort import selection_sort


def probar_funciones(tamanios: list[int]):
    listas = [[randint(0, i) for _ in range(i)] for i in tamanios]

    for nombre, funcion_ordenar in [
        ("bubble_sort", bubble_sort),
        ("merge_sort", merge_sort),
        ("selection_sort", selection_sort),
        ("bogo_sort", bogo_sort),
    ]:
        print(f"{nombre}:")

        for l in listas:
            if funcion_ordenar == bogo_sort and len(l) > 13:
                continue

            lista = list(l)

            t1 = time()
            funcion_ordenar(lista)
            t2 = time()

            print(f"  {(len(lista), t2 - t1)}")


if __name__ == "__main__":
    probar_funciones([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 100, 1000, 10000, 100000])
