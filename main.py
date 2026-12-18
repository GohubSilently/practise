# ---------- 5. Асинхронный API-клиент (httpx.AsyncClient) ----------

# Поднимаем локальный сервер, чтобы пример работал без внешней сети

import asyncio, json, threading

from http.server import BaseHTTPRequestHandler, HTTPServer

import httpx


class Handler(BaseHTTPRequestHandler):

    def do_GET(self):

        body = json.dumps({"path": self.path, "status": "ok"}).encode()

        self.send_response(200)

        self.send_header("Content-Type", "application/json")

        self.send_header("Content-Length", str(len(body)))

        self.end_headers()

        self.wfile.write(body)

    def log_message(self, *args):

        pass


server = HTTPServer(("127.0.0.1", 0), Handler)   # порт 0 = любой свободный

port = server.server_address[1]

threading.Thread(target=server.serve_forever, daemon=True).start()


async def get_json(client, path):

    r = await client.get(f"http://127.0.0.1:{port}{path}")   # await — цикл не блокируется

    return r.json()


async def main():

    async with httpx.AsyncClient() as client:       # async with — корректное закрытие

        results = await asyncio.gather(

            *(get_json(client, f"/user/{i}") for i in range(5))

        )

    for r in results:

        print(r)


asyncio.run(main())

server.shutdown()