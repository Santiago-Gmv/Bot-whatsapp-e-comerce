import asyncio
from pathlib import Path
from whatsplay import Client
from whatsplay.auth import LocalProfileAuth

from modelos.base_datos import GestorBaseDatos
from controladores.inventario import ControladorInventario
from controladores.pedidos import ControladorPedidos
from controladores.bot_whatsapp import BotNegocio
from utilidades.semilla_datos import poblar_datos

async def main():
    # 1. Preparar base de datos y datos iniciales
    db = GestorBaseDatos()
    poblar_datos()
    
    inventario = ControladorInventario(db)
    pedidos = ControladorPedidos(db)
    
    # 2. Configurar autenticación y cliente de WhatsApp
    directorio_sesion = Path.home() / "whatsapp_bot_session"
    directorio_sesion.mkdir(parents=True, exist_ok=True)
    
    auth = LocalProfileAuth(directorio_sesion)
    whatsapp_client = Client(auth=auth, headless=False)
    
    # 3. Inicializar bot de negocio
    bot_negocio = BotNegocio(whatsapp_client, inventario, pedidos)
    bot_negocio.registrar_eventos()
    
    # 4. Iniciar bot
    print("🚀 Iniciando bot de WhatsApp... Por favor, escanea el código QR si es necesario.")
    await whatsapp_client.start()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n🛑 Bot detenido.")
