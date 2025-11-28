def merge_sort(lista: list[int]) -> None:
    if len(lista) > 1:
        mitad: int = len(lista) // 2
        izquierda: list[int] = lista[:mitad]
        derecha: list[int] = lista[mitad:]

        merge_sort(izquierda)
        merge_sort(derecha)

        izq_pointer: int = 0
        der_pointer: int = 0
        idx: int = 0

        while izq_pointer < len(izquierda) and der_pointer < len(derecha):
            if izquierda[izq_pointer] < derecha[der_pointer]:
                lista[idx] = izquierda[izq_pointer]
                izq_pointer += 1
            else:
                lista[idx] = derecha[der_pointer]
                der_pointer += 1
            idx += 1

        while izq_pointer < len(izquierda):
            lista[idx] = izquierda[izq_pointer]
            izq_pointer += 1
            idx += 1

        while der_pointer < len(derecha):
            lista[idx] = derecha[der_pointer]
            der_pointer += 1
            idx += 1
