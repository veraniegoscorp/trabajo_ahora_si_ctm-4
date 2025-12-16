
from .clase_itemcarrito import item_carrito
class carrito:
    def __init__(self, cliente):
        self.id_carrito = None
        self.cliente = cliente
        self.items = []
        self.subtotal = 0.0
        self.descuento_aplicado = 0.0
        self.total = 0.0

    def agregar_items(self, producto, cantidad):
        item = item_carrito(producto, cantidad)
        self.items.append(item)
        self.calcular_subtotales()

    def calcular_subtotales(self):
        self.subtotal = sum(item.subtotal for item in self.items)

    def calcular_total(self):  # nombre corregido
        descuento = self.cliente.AplicarDescuento()
        self.descuento_aplicado = round(self.subtotal * descuento, 2)
        self.total = round(self.subtotal - self.descuento_aplicado, 2)

    def ticket(self):
        self.calcular_subtotales()
        self.calcular_total()
        print("=== TICKET DE COMPRA ===")
        print(self.cliente.get_resume())
        print("------------------------")
        for item in self.items:
            print(f"{item.producto.nombre} x{item.cantidad} = ${item.subtotal:.2f}")
        print("------------------------")
        print(f"Subtotal: ${self.subtotal:.2f}")
        print(f"Descuento aplicado: ${self.descuento_aplicado:.2f}")
        print(f"TOTAL A PAGAR: ${self.total:.2f}")
        print("========================")

#composicion porque carrito no puede existir sin items carrito
#ademas de que los items carrito son parte permanente de carrito no pueden existir por si solos
#item = item_carrito(producto,cantidad)

#la asociacion es porque carrito y cliente son clases independientes que se relacionan entre si
#carrito tiene un atributo cliente que hace referencia a un objeto de la clase cliente
#pero ninguno depende del otro para existir
#self.cliente = cliente


