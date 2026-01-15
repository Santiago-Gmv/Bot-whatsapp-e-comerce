from whatsplay import Client
from controladores.inventario import ControladorInventario
from controladores.pedidos import ControladorPedidos
from utilidades.carrito import GestorCarrito

class BotNegocio:
    def __init__(self, cliente_whatsapp: Client, inventario: ControladorInventario, pedidos: ControladorPedidos):
        self.bot = cliente_whatsapp
        self.inventario = inventario
        self.pedidos = pedidos
        self.carrito = GestorCarrito()

    def registrar_eventos(self):
        @self.bot.event("on_unread_chat")
        async def manejar_mensajes(chats):
            for chat in chats:
                cliente_id = chat['name']
                for mensaje in chat['messages']:
                    await self.procesar_comando(cliente_id, mensaje.text)

    async def procesar_comando(self, cliente_id, texto):
        texto = texto.lower().strip()

        if texto == "/catalogo":
            await self.enviar_catalogo(cliente_id)
        elif texto.startswith("/agregar"):
            await self.procesar_agregar_carrito(cliente_id, texto)
        elif texto == "/carrito":
            await self.ver_carrito(cliente_id)
        elif texto == "/comprar":
            await self.finalizar_compra(cliente_id)
        elif texto == "/pedidos":
            await self.ver_pedidos(cliente_id)
        elif texto == "/ayuda":
            await self.enviar_ayuda(cliente_id)

    async def enviar_catalogo(self, cliente_id):
        productos = self.inventario.obtener_catalogo()
        if not productos:
            await self.bot.send_message(cliente_id, "Lo siento, no hay productos disponibles en este momento.")
            return

        respuesta = "📦 *Catálogo de Productos* 📦\n\n"
        for p in productos:
            respuesta += f"ID: {p[0]} - *{p[1]}*\nPrecio: ${p[2]}\nStock: {p[3]}\n\n"
        
        respuesta += "Usa `/agregar [ID]` para añadir al carrito."
        await self.bot.send_message(cliente_id, respuesta)

    async def procesar_agregar_carrito(self, cliente_id, texto):
        partes = texto.split()
        if len(partes) < 2:
            await self.bot.send_message(cliente_id, "Formato incorrecto. Usa `/agregar [ID]`")
            return

        try:
            prod_id = int(partes[1])
            catalogo = self.inventario.obtener_catalogo()
            producto = next((p for p in catalogo if p[0] == prod_id), None)

            if producto:
                self.carrito.agregar_item(cliente_id, producto[0], producto[1], producto[2])
                await self.bot.send_message(cliente_id, f"✅ *{producto[1]}* agregado al carrito.")
            else:
                await self.bot.send_message(cliente_id, "❌ Producto no encontrado o sin stock.")
        except ValueError:
            await self.bot.send_message(cliente_id, "❌ ID de producto inválido.")

    async def ver_carrito(self, cliente_id):
        items = self.carrito.obtener_carrito(cliente_id)
        if not items:
            await self.bot.send_message(cliente_id, "Tu carrito está vacío.")
            return

        respuesta = "🛒 *Tu Carrito* 🛒\n\n"
        for item in items:
            respuesta += f"- {item['nombre']} x{item['cantidad']}: ${item['precio'] * item['cantidad']}\n"
        
        total = self.carrito.calcular_total(cliente_id)
        respuesta += f"\n*Total: ${total}*\n\nUsa `/comprar` para confirmar."
        await self.bot.send_message(cliente_id, respuesta)

    async def finalizar_compra(self, cliente_id):
        items = self.carrito.obtener_carrito(cliente_id)
        if not items:
            await self.bot.send_message(cliente_id, "No tienes nada en el carrito.")
            return

        total = self.carrito.calcular_total(cliente_id)
        detalles = ", ".join([f"{i['nombre']} (x{i['cantidad']})" for i in items])
        
        pedido_id = self.pedidos.crear_pedido(cliente_id, detalles, total)
        
        for item in items:
            self.inventario.actualizar_stock(item['id'], -item['cantidad'])
        
        self.carrito.vaciar_carrito(cliente_id)
        await self.bot.send_message(cliente_id, f"🎉 *Pedido #${pedido_id} creado con éxito!*\nTotal: ${total}\nPronto nos comunicaremos contigo.")

    async def ver_pedidos(self, cliente_id):
        pedidos = self.pedidos.obtener_pedidos_cliente(cliente_id)
        if not pedidos:
            await self.bot.send_message(cliente_id, "No tienes pedidos registrados.")
            return

        respuesta = "📋 *Tus Pedidos* 📋\n\n"
        for p in pedidos:
            respuesta += f"ID: {p[0]} | Estado: *{p[3].upper()}*\nDetalles: {p[1]}\nTotal: ${p[2]}\nFecha: {p[4]}\n\n"
        await self.bot.send_message(cliente_id, respuesta)

    async def enviar_ayuda(self, cliente_id):
        ayuda = (
            "🤖 *Asistente de Negocio* 🤖\n\n"
            "/catalogo - Ver productos\n"
            "/agregar [ID] - Añadir al carrito\n"
            "/carrito - Ver tu carrito\n"
            "/comprar - Finalizar pedido\n"
            "/pedidos - Ver tus pedidos\n"
            "/ayuda - Ver este mensaje"
        )
        await self.bot.send_message(cliente_id, ayuda)
