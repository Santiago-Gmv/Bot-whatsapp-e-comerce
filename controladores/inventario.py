from modelos.base_datos import GestorBaseDatos

class ControladorInventario:
    def __init__(self, db: GestorBaseDatos):
        self.db = db

    def obtener_catalogo(self):
        return self.db.ejecutar_consulta("SELECT id, nombre, precio, stock FROM productos WHERE stock > 0")

    def agregar_producto(self, nombre, precio, stock):
        self.db.ejecutar_consulta(
            "INSERT INTO productos (nombre, precio, stock) VALUES (?, ?, ?)",
            (nombre, precio, stock)
        )

    def actualizar_stock(self, producto_id, cantidad):
        self.db.ejecutar_consulta(
            "UPDATE productos SET stock = stock + ? WHERE id = ?",
            (cantidad, producto_id)
        )
