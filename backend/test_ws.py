import asyncio
import websockets
async def test():
    async with websockets.connect('ws://localhost:8000/ws/chat') as ws:
        print('Connected')
        await ws.send('[{"role": "user", "content": "hello"}]')
        print(await ws.recv())
asyncio.run(test())
