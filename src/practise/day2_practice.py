import asyncio
import functools

import httpx
import json
from concurrent.futures import ThreadPoolExecutor, as_completed
import inspect
import threading
import time

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        time.sleep(0.3)
        id = int(self.path.split('/')[-1])
        if id == 7:
            self.send_response(500)
            self.end_headers()
            return
        body = json.dumps({'id': id, 'value': id * 10}).encode()
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Content-length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        pass


server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
threading.Thread(target=server.serve_forever, daemon=True).start()


def time_counter(func):
    if inspect.iscoroutinefunction(func):
        @functools.wraps(func)
        async def async_wrapper(*args, **kwargs):
            start = time.perf_counter()
            try:
                return await func(*args, **kwargs)
            finally:
                print(f'{time.perf_counter() - start:.3f}')
        return async_wrapper

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            print(f'{time.perf_counter() - start:.3f}')
    return wrapper


def get_json(client: httpx.Client, path: str, port: int = server.server_port) -> dict[str, int]:
    result = client.get(f'http://127.0.0.1:{port}{path}')
    result.raise_for_status()
    return result.json()


async def aget_json(client: httpx.AsyncClient, path: str, port: int = server.server_port) -> dict[str, int]:
    result = await asyncio.wait_for(client.get(f'http://127.0.0.1:{port}{path}'), 5)
    result.raise_for_status()
    return result.json()


@time_counter
def fetch_all_sync(client: httpx.Client, ids: list[int]) -> list[dict[str, int] | Exception]:
    results: list[dict[str, int] | Exception] = []
    for id in ids:
        try:
            results.append(get_json(client, f'/item/{id}'))
        except Exception as e:
            results.append(e)
    return results


@time_counter
def fetch_all_threads(client: httpx.Client, ids: list[str]) -> list[dict[str, int] | Exception]:
    with ThreadPoolExecutor(max_workers=10) as executor:
        futures = [executor.submit(get_json, client, f'/item/{id}') for id in ids]
        results: list[dict[str, int] | Exception] = []
        for future in as_completed(futures):
            try:
                results.append(future.result())
            except Exception as e:
                results.append(e)
        return results


@time_counter
async def fetch_all_async(client: httpx.AsyncClient, ids: list[str]) -> list[dict[str, int] | BaseException]:
    results = (await asyncio.gather(
        *(aget_json(client, f'/item/{id}') for id in ids),
        return_exceptions=True
    ))
    return results


def main():
    with httpx.Client() as client:
        print(fetch_all_sync(client, list(range(10))))
        print(fetch_all_threads(client, list(range(10))))


async def amain():
    async with httpx.AsyncClient() as client:
        print(await fetch_all_async(client, list(range(10))))


if __name__ == '__main__':
    main()
    asyncio.run(amain())
