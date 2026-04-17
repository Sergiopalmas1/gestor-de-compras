# Búsqueda en Lista

# Lista global de números
numeros = [12, 45, 78, 23, 56, 89, 34, 67]


def buscar_numero(numero):
    """
    Busca un número en la lista y devuelve su índice.
    Devuelve -1 si el número no existe.
    """
    try:
        indice = numeros.index(numero)
        return indice
    except ValueError:
        return -1


def numeros_mayores(umbral):
    """
    Devuelve una nueva lista con todos los números mayores que el umbral.
    Utiliza comprensión de listas.
    """
    return [num for num in numeros if num > umbral]


def promedio_lista(lista):
    """
    Calcula y devuelve el promedio de todos los elementos.
    Usa sum() y len() para simplificar el cálculo.
    """
    if len(lista) == 0:
        return 0
    return sum(lista) / len(lista)


def ordenar_lista(lista):
    """
    Ordena los números de menor a mayor y devuelve la lista ordenada.
    Usa la función sorted() para no modificar la original.
    """
    return sorted(lista)


def mostrar_lista():
    """Muestra la lista actual."""
    print(f"\nLista actual: {numeros}\n")


def opcion_buscar():
    """Opción 1: Buscar un número."""
    mostrar_lista()
    try:
        numero = int(input("Ingrese el número a buscar: "))
        indice = buscar_numero(numero)
        
        if indice != -1:
            print(f"✓ El número {numero} se encontró en el índice {indice}.\n")
        else:
            print(f"✗ El número {numero} no se encontró en la lista.\n")
    except ValueError:
        print("Error: Ingrese un número válido.\n")


def opcion_numeros_mayores():
    """Opción 2: Obtener números mayores a un umbral."""
    mostrar_lista()
    try:
        umbral = int(input("Ingrese el umbral: "))
        resultado = numeros_mayores(umbral)
        
        if resultado:
            print(f"✓ Números mayores que {umbral}: {resultado}\n")
        else:
            print(f"No hay números mayores que {umbral}.\n")
    except ValueError:
        print("Error: Ingrese un número válido.\n")


def opcion_promedio():
    """Opción 3: Calcular el promedio."""
    mostrar_lista()
    promedio = promedio_lista(numeros)
    print(f"✓ Promedio de la lista: {promedio:.2f}\n")


def opcion_ordenar():
    """Opción 4: Ordenar la lista."""
    mostrar_lista()
    lista_ordenada = ordenar_lista(numeros)
    print(f"✓ Lista ordenada: {lista_ordenada}\n")


def mostrar_menu():
    """Muestra el menú principal."""
    print("\n" + "="*50)
    print("BÚSQUEDA EN LISTA")
    print("="*50)
    print("1. Buscar número")
    print("2. Números mayores a un umbral")
    print("3. Calcular promedio")
    print("4. Ordenar lista")
    print("5. Salir")
    print("="*50)


def main():
    """Función principal que ejecuta el programa."""
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción (1-5): ").strip()
        
        if opcion == "1":
            opcion_buscar()
        elif opcion == "2":
            opcion_numeros_mayores()
        elif opcion == "3":
            opcion_promedio()
        elif opcion == "4":
            opcion_ordenar()
        elif opcion == "5":
            print("¡Hasta luego!")
            break
        else:
            print("Opción no válida. Intente de nuevo.\n")


if __name__ == "__main__":
    main()
