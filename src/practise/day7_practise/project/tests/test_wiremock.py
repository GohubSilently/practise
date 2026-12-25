import requests

from practise.day7_practise.project.api_client import ApiClient


def test_get_user(client: ApiClient):
    stub = {
        'request': {'method': 'GET', 'url': '/users/2'},
        'response': {
            'status': 200,
            'jsonBody': {'id': 2, 'first_name': 'Janet'},
        }
    }
    r = requests.post(
        f'{client.wiremock_url}/__admin/mappings', json=stub, timeout=10
    )
    print(r.status_code)

    resp = requests.get(f'{client.wiremock_url}/users/2', timeout=10)
    print(resp.json())

    verify = {'method': 'GET', 'url': '/users/2'}
    response = requests.post(
        f'{client.wiremock_url}/__admin/requests/count', json=verify, timeout=10
    )
    print(response.json())
