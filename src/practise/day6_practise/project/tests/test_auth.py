from practise.day6_practise.project.api_client import ApiClient


def test_login_ok(client: ApiClient) -> None:
    response = client.login(
        email='eve.holt@reqres.in',
        password='cityslicka'
    )
    assert response.status_code == 200
    assert response.json()['token']


def test_login_missing_password(client: ApiClient) -> None:
    response = client.login(
        email='eve.holt@reqres.in',
        password=''
    )
    assert response.status_code == 400
    assert response.json()['error'] == 'Missing password'
