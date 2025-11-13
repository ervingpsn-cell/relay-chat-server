import os
import asyncio
import websockets

connected_clients = set()

async def relay_handler(websocket):
    # Agregar nuevo cliente
    connected_clients.add(websocket)
    print("Cliente conectado. Total:", len(connected_clients))

    try:
        async for message in websocket:
            # Reenviar el mensaje a todos los demás
            for client in connected_clients:
                if client != websocket:
                    await client.send(message)
    except Exception as e:
        print("Error en cliente:", e)
    finally:
        # Quitar cliente cuando se desconecte
        connected_clients.remove(websocket)
        print("Cliente desconectado. Total:", len(connected_clients))


async def main():
    # Render expone el puerto en la variable de entorno PORT
    port = int(os.environ.get("PORT", "8765"))
    print(f"Servidor relay escuchando en puerto {port}")

    async with websockets.serve(
        relay_handler,
        host="0.0.0.0",
        port=port
    ):
        await asyncio.Future()  # correr para siempre


if __name__ == "__main__":
    asyncio.run(main())
