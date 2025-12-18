
import bd_crud.conexion_oracle

from bd_crud.crud_clientes import insertar_cliente
from bd_crud.crud_carrito import insertar_carrito, actualizar_totales
from bd_crud.crud_producto import obtener_productos
from bd_crud.crud_item_carrito import insertar_item_carrito

from clases.clase_cliente import cliente
from clases.clase_carrito import carrito
from clases.clase_producto import producto

# Validadores
from clases.clase_validacioncorreo import validar_email
from clases.clase_validacionrut import validar_rut
from clases.clase_validacioncontraseña import validar_contrasena

# Hash
from clases.clase_hashpassword import hash_password

# Tkinter
import tkinter as tk
from tkinter import messagebox



# REGISTRO CLIENTE (TKINTER)

def crear_cliente_y_carrito():
    root = tk.Tk()
    root.title("Registro de Cliente")

    nombre = tk.StringVar()
    email = tk.StringVar()
    rut = tk.StringVar()
    nivel = tk.StringVar(value="general")
    contrasena = tk.StringVar()

    tk.Label(root, text="Nombre").grid(row=0, column=0, padx=10, pady=5)
    tk.Entry(root, textvariable=nombre).grid(row=0, column=1)

    tk.Label(root, text="Email").grid(row=1, column=0, padx=10, pady=5)
    tk.Entry(root, textvariable=email).grid(row=1, column=1)

    tk.Label(root, text="RUT").grid(row=2, column=0, padx=10, pady=5)
    tk.Entry(root, textvariable=rut).grid(row=2, column=1)

    tk.Label(root, text="Nivel (general/estudiante)").grid(row=3, column=0, padx=10, pady=5)
    tk.Entry(root, textvariable=nivel).grid(row=3, column=1)

    tk.Label(root, text="Contraseña").grid(row=4, column=0, padx=10, pady=5)
    tk.Entry(root, textvariable=contrasena, show="*").grid(row=4, column=1)

    resultado = {"cliente": None, "carrito": None}

    def registrar():
        if not validar_email(email.get()):
            messagebox.showerror("Error", "Email inválido")
            return

        if not validar_rut(rut.get()):
            messagebox.showerror("Error", "RUT inválido")
            return

        es_valida, motivos = validar_contrasena(contrasena.get())
        if not es_valida:
            messagebox.showerror("Error", "\n".join(motivos))
            return

        nivel_valor = nivel.get().lower()
        if nivel_valor not in ["general", "estudiante"]:
            nivel_valor = "general"

        hash_pass = hash_password(contrasena.get())

        id_cliente = insertar_cliente(
            rut.get(),
            nombre.get(),
            email.get(),
            hash_pass,
            nivel_valor
        )

        if id_cliente is None:
            messagebox.showerror("Error", "No se pudo crear el cliente")
            return

        nuevo_cliente = cliente(
            nombre.get(),
            email.get(),
            rut.get(),
            nivel_valor,
            hash_pass,
            id_cliente
        )

        id_carrito = insertar_carrito(id_cliente)
        if id_carrito is None:
            messagebox.showerror("Error", "No se pudo crear el carrito")
            return

        car = carrito(nuevo_cliente)
        car.id_carrito = id_carrito

        resultado["cliente"] = nuevo_cliente
        resultado["carrito"] = car
        root.destroy()

    tk.Button(root, text="Registrar", command=registrar).grid(row=5, column=1, pady=10)

    root.mainloop()
    return resultado["cliente"], resultado["carrito"]


# =========================
# PRODUCTOS / CARRITO (CONSOLA)
# =========================
def listar_productos():
    print("\n=== Productos disponibles ===")
    productos = obtener_productos()
    if not productos:
        print("No hay productos.")
        return []

    for row in productos:
        print(f"- Código: {row[0]} | Nombre: {row[1]} | Precio Neto: ${row[2]} | Estado: {row[3]}")
    return productos


def buscar_producto(codigo, lista):
    for row in lista:
        if int(row[0]) == int(codigo):
            if str(row[3]).strip().lower() != "activo":
                print("Producto no activo.")
                return None
            return producto(int(row[0]), row[1], float(row[2]))
    return None


def agregar_producto(car):
    lista = listar_productos()
    if not lista:
        return

    codigo = input("Código del producto: ").strip()
    prod = buscar_producto(codigo, lista)
    if prod is None:
        print("Producto no encontrado.")
        return

    try:
        cantidad = int(input("Cantidad: "))
        if cantidad <= 0:
            print("Cantidad inválida.")
            return
    except ValueError:
        print("Cantidad inválida.")
        return

    car.agregar_items(prod, cantidad)
    car.calcular_subtotales()
    car.calcular_total()

    item = car.items[-1]
    insertar_item_carrito(car.id_carrito, prod.codigo, cantidad, item.subtotal)

    print(f"Agregado: {prod.nombre} x{cantidad}")
    print(f"Total carrito: ${car.total:.2f}")


def mostrar_ticket(car):
    car.calcular_subtotales()
    car.calcular_total()
    car.ticket()

    actualizar_totales(
        car.id_carrito,
        car.subtotal,
        car.descuento_aplicado,
        car.total
    )


# =========================
# MAIN
# =========================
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
                print("Primero crea cliente y carrito.")
            else:
                agregar_producto(carrito_actual)

        elif op == "3":
            if carrito_actual is None:
                print("No hay carrito activo.")
            else:
                mostrar_ticket(carrito_actual)

        elif op == "4":
            print("Saliendo...")
            break



