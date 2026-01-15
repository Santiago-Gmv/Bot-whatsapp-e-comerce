class GestorCarrito:
    def __init__(self):
        self.carritos = {}

    def agregar_item(self, cliente_id, producto_id, nombre, precio, cantidad=1):
        if cliente_id not in self.carritos:
            self.carritos[cliente_id] = []
        
        for item in self.carritos[cliente_id]:
            if item['id'] == producto_id:
                item['cantidad'] += cantidad
                return
        
        self.carritos[cliente_id].append({
            'id': producto_id,
            'nombre': nombre,
            'precio': precio,
            'cantidad': cantidad
        })

    def obtener_carrito(self, cliente_id):
        return self.carritos.get(cliente_id, [])

    def vaciar_carrito(self, cliente_id):
        if cliente_id in self.carritos:
            del self.carritos[cliente_id]

    def calcular_total(self, cliente_id):
        carrito = self.obtener_carrito(cliente_id)
        return sum(item['precio'] * item['cantidad'] for item in carrito)
