import allure
import pytest


@allure.feature('Авторизация')
@allure.story('Успешный логин')
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.smoke
def test_client_success_login(client):
    with allure.step('Ввожу корректный password'):
        client_info = client.login(
            user='admin',
            password='secret'
        )
        assert client_info['user'] == 'admin'
        assert client_info['token'] == 'abc'

@allure.feature('Авторизация')
@allure.story('Неуспеный логин')
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.smoke
def test_client_failure_login(client):
    with allure.step('Ввожу некорректный password'):
        with pytest.raises(ValueError):
            client.login(
                user='admin',
                password='abc'
            )
