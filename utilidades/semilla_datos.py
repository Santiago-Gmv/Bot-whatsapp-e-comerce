from modelos.base_datos import GestorBaseDatos
from controladores.inventario import ControladorInventario

def poblar_datos():
    db = GestorBaseDatos()
    inventario = ControladorInventario(db)
    
    # Solo agregar si el catálogo está vacío
    if not inventario.obtener_catalogo():
        productos = [
            ("Café Espresso", 2.50, 50),
            ("Croissant de Mantequilla", 1.80, 30),
            ("Té Verde", 2.00, 40),
            ("Sándwich de Jamón y Queso", 4.50, 20),
            ("Muffin de Chocolate", 2.20, 25)
        ]
        
        for nombre, precio, stock in productos:
            inventario.agregar_producto(nombre, precio, stock)
        print("✅ Base de datos poblada con productos iniciales.")
    else:
        print("ℹ️ La base de datos ya tiene productos.")

if __name__ == "__main__":
    poblar_datos()
