def suma(lista: list, pi: int, pf: int) -> int:
    if pi > pf:
        return 0
    if pi > len(lista):
        return 0
    return lista[pi - 1] + suma(lista, pi + 1, pf)

def lista() -> list[int]:
    while True:
        try:
            raw = input("Ingrese los números separados por comas: ")
            return [int(x.strip()) for x in raw.split(",")]
        except ValueError:
            print("Solo se permiten enteros separados por comas. Intente de nuevo.")

def posicion(nombre: str, limite: int) -> int:
    while True:
        try:
            valor = int(input(f"Ingrese la posición {nombre} (1 – {limite}): "))
            if 1 <= valor <= limite:
                return valor
            print(f"Debe estar entre 1 y {limite}.")
        except ValueError:
            print("Entrada inválida. Ingrese un entero.")

lista = lista()
print(f"\nLista: {lista}")
pi = posicion("inicial (PI)", len(lista))
pf = posicion("final (PF)", len(lista))

segmento = lista[pi : pf - 1]
print(f"\nPI: {lista[pi - 1]}")
print(f"PF: {lista[pf - 1]}")
print(f"\nSegmento: {segmento}")

if len(segmento) == 0:
    print("No hay elementos entre PI y PF.")
elif len(segmento) == 1:
    print(f"Solo un elemento entre PI y PF\nResultado: {segmento[0]}")
else:
    resultado = suma(lista, pi, pf)
    expresion = " + ".join(str(x) for x in segmento)
    print(f"\nSuma: {expresion} = {resultado}")
    print(f"Resultado: {resultado}")