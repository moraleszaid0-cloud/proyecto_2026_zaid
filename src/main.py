
# ==========================================
# SISTEMA DE GESTION - MUEBLERIA MORALES
# Autor: Zaid Carbajal Morales
# Metodologia: Scrum
# ==========================================

productos = []
ventas = []

def registrar_producto():
    print("\n--- REGISTRAR PRODUCTO ---")
    nombre = input("Nombre del producto: ")
    precio = float(input("Precio: $"))
    cantidad = int(input("Cantidad disponible: "))

    productos.append({
        "nombre": nombre,
        "precio": precio,
        "cantidad": cantidad
    })

    print("Producto registrado correctamente.")

def mostrar_productos():
    print("\n--- CATALOGO DE PRODUCTOS ---")

    if not productos:
        print("No hay productos registrados.")
        return

    for i, producto in enumerate(productos, 1):
        print(f"{i}. {producto['nombre']} | "
              f"${producto['precio']:.2f} | "
              f"Existencias: {producto['cantidad']}")

def registrar_venta():
    mostrar_productos()

    if not productos:
        return

    try:
        opcion = int(input("\nSelecciona el numero del producto: "))
        if opcion < 1 or opcion > len(productos):
            print("Producto no valido.")
            return

        producto = productos[opcion - 1]
        cantidad = int(input("Cantidad a vender: "))

        if cantidad <= 0 or cantidad > producto["cantidad"]:
            print("Cantidad no disponible.")
            return

        total = producto["precio"] * cantidad
        producto["cantidad"] -= cantidad

        ventas.append({
            "producto": producto["nombre"],
            "cantidad": cantidad,
            "total": total
        })

        print(f"Venta registrada. Total: ${total:.2f}")

    except ValueError:
        print("Ingresa un valor numerico valido.")

def reporte_ventas():
    print("\n--- REPORTE DE VENTAS ---")

    if not ventas:
        print("Todavia no hay ventas registradas.")
        return

    total = 0

    for venta in ventas:
        print(f"{venta['producto']} | "
              f"Cantidad: {venta['cantidad']} | "
              f"Total: ${venta['total']:.2f}")
        total += venta["total"]

    print(f"\nTOTAL DE INGRESOS: ${total:.2f}")

def menu():
    while True:
        print("\n================================")
        print("     MUEBLERIA MORALES")
        print(" SISTEMA DE VENTAS E INVENTARIO")
        print("================================")
        print("1. Registrar producto")
        print("2. Mostrar productos")
        print("3. Registrar venta")
        print("4. Reporte de ventas")
        print("5. Salir")

        opcion = input("\nSelecciona una opcion: ")

        if opcion == "1":
            registrar_producto()
        elif opcion == "2":
            mostrar_productos()
        elif opcion == "3":
            registrar_venta()
        elif opcion == "4":
            reporte_ventas()
        elif opcion == "5":
            print("Gracias por utilizar el sistema.")
            break
        else:
            print("Opcion no valida.")

if __name__ == "__main__":
    menu()
