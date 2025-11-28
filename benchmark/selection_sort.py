def selection_sort(lista: list[int]) -> None:
    len_lista: int = len(lista)

    for i in range(len_lista):
        min_idx: int = i

        for j in range(i + 1, len_lista):
            if lista[j] < lista[min_idx]:
                min_idx = j

        if min_idx != i:
            lista[i], lista[min_idx] = lista[min_idx], lista[i]
