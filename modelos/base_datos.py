import sqlite3
import os

class GestorBaseDatos:
    def __init__(self, ruta_db='datos/db/negocio.db'):
        self.ruta_db = ruta_db
        self._inicializar_tablas()

    def _conectar(self):
        return sqlite3.connect(self.ruta_db)

    def _inicializar_tablas(self):
        os.makedirs(os.path.dirname(self.ruta_db), exist_ok=True)
        with self._conectar() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS productos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL,
                    precio REAL NOT NULL,
                    stock INTEGER DEFAULT 0
                )
            ''')
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS pedidos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    cliente_id TEXT NOT NULL,
                    detalles TEXT NOT NULL,
                    total REAL NOT NULL,
                    estado TEXT DEFAULT 'pendiente',
                    fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            conn.commit()

    def ejecutar_consulta(self, consulta, parametros=()):
        with self._conectar() as conn:
            cursor = conn.cursor()
            cursor.execute(consulta, parametros)
            conn.commit()
            return cursor.fetchall()

    def obtener_uno(self, consulta, parametros=()):
        with self._conectar() as conn:
            cursor = conn.cursor()
            cursor.execute(consulta, parametros)
            return cursor.fetchone()
