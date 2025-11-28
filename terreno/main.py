from time import time


def main():
    postes = leer_archivo("campo.in")

    envoltura = monotone_chain_algorithm(postes)

    triangulo = fuerza_bruta2(envoltura)

    with open("campo.out", "w") as outf:
        outf.writelines(f"{x} {y}\n" for x, y in triangulo)


def leer_archivo(archivo: str) -> list[tuple[int, int]]:
    ret = []
    with open(archivo, "r") as inf:
        for linea in inf.readlines():
            poste = tuple(int(i) for i in linea.split(" ", 1))

            if poste == (-1, -1):
                break

            ret.append(poste)

    return ret


def fuerza_bruta(postes: list[tuple[int, int]]) -> tuple[tuple[int, int], tuple[int, int], tuple[int, int]]:
    area: float = 0
    mejores_postes: tuple[tuple[int, int], tuple[int, int], tuple[int, int]] = None

    p: list[tuple[int, int]] = [None] * 3
    for p[0] in postes:
        for p[1] in postes:
            for p[2] in postes:
                area = max(area, calcular_area_triangulo(*p))
                mejores_postes = tuple(p)

    print(f"Area maxima: {area}")
    print(f"Postes: {mejores_postes}")

    return mejores_postes


def fuerza_bruta2(postes: list[tuple[int, int]]):
    print(f"{len(postes) = }")
    area: float = 0
    mejores_postes: tuple[tuple[int, int], tuple[int, int], tuple[int, int]] = None

    p: list[tuple[int, int]] = [None] * 3

    for i, p[0] in enumerate(postes):
        for j, p[1] in enumerate(postes[i + 1 :], i + 1):
            for p[2] in postes[j + 1 :]:
                area = max(area, calcular_area_triangulo(*p))
                mejores_postes = tuple(p)

    print(f"Area maxima: {area}")
    print(f"Postes: {mejores_postes}")

    return mejores_postes


def calcular_area_triangulo(p1: tuple[int, int], p2: tuple[int, int], p3: tuple[int, int]) -> float:
    x1, y1 = p1
    x2, y2 = p2
    x3, y3 = p3

    return abs(x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2)) / 2


def producto_cruz(o: tuple[int, int], a: tuple[int, int], b: tuple[int, int]) -> int:
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


# Input: a list P of points in the plane.
def monotone_chain_algorithm(postes: list[tuple[int, int]]) -> list[tuple[int, int]]:
    # Initialize U and L as empty lists.
    # The lists will hold the vertices of upper and lower hulls respectively.
    U: list[tuple[int, int]] = []
    L: list[tuple[int, int]] = []

    # Sort the points of P by x-coordinate (in case of a tie, sort by y-coordinate).
    ordenados = sorted(postes)  # Por defecto python los ordena asi

    # for i = 1, 2, ..., n:
    for p in ordenados:

        # while
        while (
            len(L) >= 2  # L contains at least two points
            and producto_cruz(
                # and the sequence of last two points of L and the point P[i] does not make a counter-clockwise turn:
                # *El producto cruz retorna positivo si O->A->B es un giro a la izquierda (antihorario), negativo si es a la derecha (horario), y 0 si son colineales.
                L[-2],
                L[-1],
                p,
            )
            <= 0
        ):
            # remove the last point from L
            L.pop()

        # append P[i] to L
        L.append(p)

    # for i = n, n-1, ..., 1:
    for p in reversed(ordenados):

        # while U contains at least two points and the sequence of last two points of U and the point P[i] does not make a counter-clockwise turn:
        while len(U) >= 2 and producto_cruz(U[-2], U[-1], p) <= 0:
            # remove the last point from U
            U.pop()

        # append P[i] to U
        U.append(p)

    # Remove the last point of each list (it's the same as the first point of the other list).
    # Concatenate L and U to obtain the convex hull of P.
    return L[:-1] + U[:-1]

    # Points in the result will be listed in counter-clockwise order.


if __name__ == "__main__":
    main()
