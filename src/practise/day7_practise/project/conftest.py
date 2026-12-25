import os

import pytest

from practise.day7_practise.project.api_client import ApiClient


@pytest.fixture(scope="session")
def client() -> ApiClient:
    print('Открытие сессии')
    client = ApiClient(api_key=os.environ.get('API_KEY'))
    yield client
    client.close()
    print('Закрытие сессии')
