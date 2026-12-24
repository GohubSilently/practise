import pytest

from practise.day5_practice.project.api_client import ApiClient


@pytest.fixture(scope='session')
def client():
    print('Создаю клиент')
    yield ApiClient()
    print('\nЗакрываю клиент')


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.failed:
        print(f'[hook] Тест упал - {item.name}')
