from modelos.base_datos import GestorBaseDatos

class ControladorPedidos:
    def __init__(self, db: GestorBaseDatos):
        self.db = db

    def crear_pedido(self, cliente_id, detalles, total):
        self.db.ejecutar_consulta(
            "INSERT INTO pedidos (cliente_id, detalles, total) VALUES (?, ?, ?)",
            (cliente_id, detalles, total)
        )
        return self.db.obtener_uno("SELECT last_insert_rowid()")[0]

    def obtener_pedidos_cliente(self, cliente_id):
        return self.db.ejecutar_consulta(
            "SELECT id, detalles, total, estado, fecha FROM pedidos WHERE cliente_id = ? ORDER BY fecha DESC",
            (cliente_id,)
        )

    def actualizar_estado_pedido(self, pedido_id, nuevo_estado):
        self.db.ejecutar_consulta(
            "UPDATE pedidos SET estado = ? WHERE id = ?",
            (nuevo_estado, pedido_id)
        )
