import bd_crud.conexion_oracle
from bd_crud.crud_clientes import insertar_cliente
from bd_crud.crud_carrito import *
from bd_crud.crud_producto import obtener_productos
from bd_crud.crud_item_carrito import *
from clases.clase_cliente import cliente
from clases.clase_carrito import carrito
from clases.clase_producto import producto

# Validadores
from clases.clase_validacioncorreo import validar_email
from clases.clase_validacionrut import validar_rut
from clases.clase_validacioncontraseña import validar_contrasena

# Hash con bcrypt
from clases.clase_hashpassword import hash_password



def crear_cliente_y_carrito():
    print("=== Registro de Cliente ===")
    nombre = input("Nombre: ").strip()
    email = input("Email: ").strip()
    rut = input("RUT (formato 12.345.678-9): ").strip()
    nivel = input("Nivel (General/Estudiante): ").strip().lower()
    if nivel not in ["general", "estudiante"]:
        nivel = "general"

    # Validaciones
    if not validar_email(email):
        print("❌ Email inválido.")
        return None, None
    if not validar_rut(rut):
        print("❌ RUT inválido.")
        return None, None

    contrasena_plana = input("Contraseña: ").strip()
    es_valida, motivos = validar_contrasena(contrasena_plana)
    if not es_valida:
        print("❌ Contraseña inválida por:")
        for m in motivos:
            print(f"   - {m}")
        return None, None

    contrasena_hash = hash_password(contrasena_plana)

    # Insertar cliente
    id_cliente = insertar_cliente(rut, nombre, email, contrasena_hash, nivel)
    if id_cliente is None:
        print("❌ No se pudo crear el cliente.")
        return None, None

    nuevo_cliente = cliente(nombre, email, rut, nivel, contrasena_hash, id_cliente)
    print(f"✅ Cliente creado con ID: {id_cliente}")

    # Crear carrito automáticamente
    id_carrito = insertar_carrito(nuevo_cliente.id_cliente)
    if id_carrito is None:
        print("❌ No se pudo crear el carrito.")
        return nuevo_cliente, None

    car = carrito(nuevo_cliente)
    car.id_carrito = id_carrito
    print(f"🛒 Carrito creado con ID: {id_carrito}")
    return nuevo_cliente, car


def listar_productos():
    print("=== Productos disponibles ===")
    productos = obtener_productos()
    if not productos:
        print("No hay productos.")
        return []

    for row in productos:
        codigo, nombre, precio_neto, estado = row[0], row[1], row[2], row[3]
        print(f"- Código: {codigo} | Nombre: {nombre} | Precio Neto: ${precio_neto} | Estado: {estado}")
    return productos


def buscar_producto(codigo, lista):
    for row in lista:
        cod, nombre, precio_neto, estado = int(row[0]), row[1], float(row[2]), str(row[3] or "")
        if cod == int(codigo):
            if estado.strip().lower() != "activo":
                print("❌ Este producto no está ACTIVO.")
                return None
            return producto(cod, nombre, precio_neto)
    return None


def agregar_producto(car):
    lista = listar_productos()
    if not lista:
        return

    codigo = input("Código del producto: ").strip()
    prod = buscar_producto(codigo, lista)
    if prod is None:
        return

    try:
        cantidad = int(input("Cantidad: ").strip())
        if cantidad <= 0:
            print("❌ La cantidad debe ser mayor a 0.")
            return
    except ValueError:
        print("❌ Cantidad inválida.")
        return

    # Agregar al carrito en memoria
    car.agregar_items(prod, cantidad)
    car.calcular_subtotales()
    car.calcular_total()

    # Insertar ítem en BD
    item_obj = car.items[-1]
    insertar_item_carrito(car.id_carrito, prod.codigo, cantidad, item_obj.subtotal)
    print(f"✅ Agregado: {prod.nombre} x{cantidad} | Subtotal: ${item_obj.subtotal:.2f}")
    print(f"Total carrito: ${car.total:.2f}")


def mostrar_ticket(car):
    car.calcular_subtotales()
    car.calcular_total()
    car.ticket()
    actualizar_totales(car.id_carrito, car.subtotal, car.descuento_aplicado, car.total)


if __name__ == "__main__":
    cliente_actual = None
    carrito_actual = None

    while True:
        print("\n=== MENÚ ===")
        print("1. Crear cliente y carrito")
        print("2. Agregar producto al carrito")
        print("3. Ver ticket y finalizar compra")
        print("4. Salir")
        op = input("Opción: ").strip()

        if op == "1":
            cliente_actual, carrito_actual = crear_cliente_y_carrito()

        elif op == "2":
            if carrito_actual is None:
                print("Primero crea cliente y carrito (opción 1).")
            else:
                agregar_producto(carrito_actual)

        elif op == "3":
            if carrito_actual is None:
                print("No hay carrito activo.")
            else:
                mostrar_ticket(carrito_actual)

        elif op == "4":
            break



