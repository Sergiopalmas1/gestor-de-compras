# Directorio de Contactos

def agregar_contacto(directorio):
    """Agrega un nuevo contacto al directorio."""
    try:
        nombre = input("Ingrese el nombre del contacto: ").strip()
        if not nombre:
            print("El nombre no puede estar vacío.\n")
            return
        
        if nombre in directorio:
            print(f"El contacto '{nombre}' ya existe en el directorio.\n")
            return
        
        email = input("Ingrese el email: ").strip()
        telefono = input("Ingrese el teléfono: ").strip()
        ciudad = input("Ingrese la ciudad: ").strip()
        
        if not all([email, telefono, ciudad]):
            print("Todos los campos son obligatorios.\n")
            return
        
        directorio[nombre] = {
            "email": email,
            "teléfono": telefono,
            "ciudad": ciudad
        }
        
        print(f"✓ Contacto '{nombre}' agregado exitosamente.\n")
    except Exception as e:
        print(f"Error al agregar contacto: {e}\n")


def ver_todos_contactos(directorio):
    """Muestra todos los contactos del directorio."""
    if not directorio:
        print("El directorio de contactos está vacío.\n")
        return
    
    print("\n" + "="*60)
    print("DIRECTORIO DE CONTACTOS")
    print("="*60)
    
    for nombre, datos in directorio.items():
        print(f"\nNombre: {nombre}")
        for clave, valor in datos.items():
            print(f"  {clave}: {valor}")
        print("-" * 60)
    print()


def buscar_por_nombre(directorio):
    """Busca un contacto por nombre usando .get()."""
    nombre = input("Ingrese el nombre del contacto a buscar: ").strip()
    
    contacto = directorio.get(nombre)
    
    if contacto:
        print("\n" + "="*50)
        print(f"CONTACTO: {nombre}")
        print("="*50)
        for clave, valor in contacto.items():
            print(f"{clave}: {valor}")
        print("="*50 + "\n")
    else:
        print(f"El contacto '{nombre}' no se encontró en el directorio.\n")


def actualizar_telefono(directorio):
    """Actualiza el teléfono de un contacto existente."""
    if not directorio:
        print("El directorio está vacío.\n")
        return
    
    nombre = input("Ingrese el nombre del contacto: ").strip()
    
    contacto = directorio.get(nombre)
    
    if contacto:
        nuevo_telefono = input(f"Ingrese el nuevo teléfono (actual: {contacto['teléfono']}): ").strip()
        
        if not nuevo_telefono:
            print("El teléfono no puede estar vacío.\n")
            return
        
        directorio[nombre]["teléfono"] = nuevo_telefono
        print(f"✓ Teléfono de '{nombre}' actualizado correctamente.\n")
    else:
        print(f"El contacto '{nombre}' no se encontró en el directorio.\n")


def eliminar_contacto(directorio):
    """Elimina un contacto del directorio usando .pop()."""
    if not directorio:
        print("El directorio está vacío.\n")
        return
    
    nombre = input("Ingrese el nombre del contacto a eliminar: ").strip()
    
    contacto_eliminado = directorio.pop(nombre, None)
    
    if contacto_eliminado:
        print(f"✓ Contacto '{nombre}' eliminado del directorio.\n")
    else:
        print(f"El contacto '{nombre}' no se encontró en el directorio.\n")


def mostrar_menu():
    """Muestra el menú principal."""
    print("\n" + "="*50)
    print("DIRECTORIO DE CONTACTOS")
    print("="*50)
    print("1. Agregar contacto")
    print("2. Ver todos los contactos")
    print("3. Buscar por nombre")
    print("4. Actualizar teléfono")
    print("5. Eliminar contacto")
    print("6. Salir")
    print("="*50)


def main():
    """Función principal que ejecuta el programa."""
    directorio = {}
    
    # Datos de ejemplo para demostración
    directorio["Juan Pérez"] = {
        "email": "juan@email.com",
        "teléfono": "555-1234",
        "ciudad": "Madrid"
    }
    directorio["María García"] = {
        "email": "maria@email.com",
        "teléfono": "555-5678",
        "ciudad": "Barcelona"
    }
    
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción (1-6): ").strip()
        
        if opcion == "1":
            agregar_contacto(directorio)
        elif opcion == "2":
            ver_todos_contactos(directorio)
        elif opcion == "3":
            buscar_por_nombre(directorio)
        elif opcion == "4":
            actualizar_telefono(directorio)
        elif opcion == "5":
            eliminar_contacto(directorio)
        elif opcion == "6":
            print("¡Hasta luego!")
            break
        else:
            print("Opción no válida. Intente de nuevo.\n")


if __name__ == "__main__":
    main()
