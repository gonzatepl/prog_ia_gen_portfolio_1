class Cliente:
    def __init__(self, id, direccion, telefono, email):
        self.id = id
        self.direccion = direccion
        self.telefono = telefono
        self.email = email
        self.pedidos = []  # lista de pedidos realizados

    def agregar_pedido(self, pedido):
        self.pedidos.append(pedido)

class Producto:
    def __init__(self, id, denominacion, proveedor):
        self.id = id
        self.denominacion = denominacion
        self.proveedor = proveedor

class LineaProducto:
    def __init__(self, producto, cantidad, precio):
        self.producto = producto  # referencia a Producto
        self.cantidad = cantidad
        self.precio = precio

    def subtotal(self):
        return self.cantidad * self.precio

class Pedido:
    def __init__(self, id, fechaRealizacion, estado, cliente):
        self.id = id
        self.fechaRealizacion = fechaRealizacion
        self.estado = estado
        self.lineas = []  # lista de LineaProducto
        self.total = 0
        self.cliente = cliente
        self.pago = None
        self.envio = None

    def agregar_linea(self, linea):
        self.lineas.append(linea)
        self.calcular_total()

    def calcular_total(self):
        self.total = sum(linea.subtotal() for linea in self.lineas)

    def asignar_pago(self, pago):
        self.pago = pago

    def asignar_envio(self, envio):
        self.envio = envio

class Pago:
    def __init__(self, id, fechaPago, monto):
        self.id = id
        self.fechaPago = fechaPago
        self.monto = monto

    def esta_pagado(self):
        return self.monto > 0

class Carrito_compra:
    def __init__(self, id, fechaCreacion):
        self.id = id
        self.fechaCreacion = fechaCreacion
        self.lineas = []  # lista de LineaProducto

    def agregar_producto(self, producto, cantidad, precio):
        linea = LineaProducto(producto, cantidad, precio)
        self.lineas.append(linea)

    def vaciar(self):
        self.lineas.clear()

class Envio:
    def __init__(self, id, direccion_facturacion, fechaEnvio, compania):
        self.id = id
        self.direccion_facturacion = direccion_facturacion
        self.finalizado = False
        self.fechaEnvio = fechaEnvio
        self.compania = compania

    def marcar_finalizado(self):
        self.finalizado = True
