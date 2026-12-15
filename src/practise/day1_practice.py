import functools
import time
from contextlib import contextmanager
from dataclasses import dataclass
from enum import StrEnum


class Browser(StrEnum):
    CHROME = 'chrome'
    FIREFOX = 'firefox'


@dataclass(frozen=True)
class TestConfig:
    base_url: str
    browser: Browser
    timeout: float = 10.0

def retry(times: int = 3, delay: float = 1.0, exceptions=(TimeoutError,)):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exp = None
            for i in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    last_exp = e
                    print(f'Попытка {i}/{times} не удалась: {last_exp}')
                    if i < times:
                        time.sleep(delay)
            raise last_exp
        return wrapper
    return decorator


@contextmanager
def browser_session(config: TestConfig):
    try:
        print('start', config.browser)
        yield config
    finally:
        print('quit', config.browser)


user_ids = lambda count: (f'user_{id}' for id in range(1, count + 1))

attempts: dict = {}

@retry()
def load(user_id: str) -> str:
    last_attempt = attempts.get(user_id, 0)
    if last_attempt == 0:
        attempts[user_id] = last_attempt + 1
        raise TimeoutError
    return f'{user_id} loaded successfully'


def run():
    config = TestConfig(base_url='http://127.0.0.1:8000', browser=Browser.CHROME)
    with browser_session(config) as session:
        gen = user_ids(3)
        for user_id in gen:
            print(load(user_id))


if __name__ == '__main__':
    run()
