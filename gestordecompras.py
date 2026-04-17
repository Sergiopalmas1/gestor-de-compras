# Gestor de Lista de Compras

def agregar_articulo(lista_compras):
    """Agrega un nuevo artículo a la lista de compras."""
    try:
        producto = input("Ingrese el nombre del producto: ").strip()
        if not producto:
            print("El nombre del producto no puede estar vacío.\n")
            return
        
        precio = float(input("Ingrese el precio del producto: $"))
        cantidad = int(input("Ingrese la cantidad: "))
        
        if precio < 0 or cantidad < 0:
            print("El precio y la cantidad no pueden ser negativos.\n")
            return
        
        articulo = {
            "producto": producto,
            "precio": precio,
            "cantidad": cantidad
        }
        
        lista_compras.append(articulo)
        print(f"✓ {producto} agregado a la lista.\n")
    except ValueError:
        print("Error: Ingrese valores válidos para precio (número) y cantidad (número entero).\n")


def ver_lista_compras(lista_compras):
    """Muestra todos los artículos de la lista de compras."""
    if not lista_compras:
        print("La lista de compras está vacía.\n")
        return
    
    print("\n" + "="*50)
    print("LISTA DE COMPRAS")
    print("="*50)
    
    for i, articulo in enumerate(lista_compras, 1):
        for clave, valor in articulo.items():
            if clave == "precio":
                print(f"  {clave}: ${valor:.2f}")
            else:
                print(f"  {clave}: {valor}")
        print("-" * 50)


def calcular_total(lista_compras):
    """Calcula el total de la lista de compras."""
    if not lista_compras:
        print("La lista de compras está vacía. Total: $0.00\n")
        return
    
    total = 0
    print("\n" + "="*50)
    print("DESGLOSE DE COSTOS")
    print("="*50)
    
    for articulo in lista_compras:
        subtotal = articulo["precio"] * articulo["cantidad"]
        total += subtotal
        print(f"{articulo['producto']}: ${articulo['precio']:.2f} × {articulo['cantidad']} = ${subtotal:.2f}")
    
    print("="*50)
    print(f"TOTAL: ${total:.2f}")
    print("="*50 + "\n")


def eliminar_articulo(lista_compras):
    """Elimina un artículo de la lista de compras."""
    if not lista_compras:
        print("La lista de compras está vacía.\n")
        return
    
    producto_eliminar = input("Ingrese el nombre del producto a eliminar: ").strip()
    
    articulo_encontrado = None
    for articulo in lista_compras:
        if articulo["producto"].lower() == producto_eliminar.lower():
            articulo_encontrado = articulo
            break
    
    if articulo_encontrado:
        lista_compras.remove(articulo_encontrado)
        print(f"✓ {producto_eliminar} eliminado de la lista.\n")
    else:
        print(f"El producto '{producto_eliminar}' no se encontró en la lista.\n")


def mostrar_menu():
    """Muestra el menú principal."""
    print("\n" + "="*50)
    print("GESTOR DE LISTA DE COMPRAS")
    print("="*50)
    print("1. Agregar artículo")
    print("2. Ver lista de compras")
    print("3. Calcular total")
    print("4. Eliminar artículo")
    print("5. Salir")
    print("="*50)


def main():
    """Función principal que ejecuta el programa."""
    lista_compras = []
    
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción (1-5): ").strip()
        
        if opcion == "1":
            agregar_articulo(lista_compras)
        elif opcion == "2":
            ver_lista_compras(lista_compras)
        elif opcion == "3":
            calcular_total(lista_compras)
        elif opcion == "4":
            eliminar_articulo(lista_compras)
        elif opcion == "5":
            print("¡Hasta luego!")
            break
        else:
            print("Opción no válida. Intente de nuevo.\n")


if __name__ == "__main__":
    main()
