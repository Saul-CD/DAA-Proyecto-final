from random import shuffle


def bogo_sort(lista: list[int]) -> None:
    def esta_ordenada(l: list[int]) -> bool:
        if len(l) < 2:
            return True

        for idx in range(len(l) - 1):
            if l[idx] > l[idx + 1]:
                return False
        return True

    while not esta_ordenada(lista):
        shuffle(lista)
