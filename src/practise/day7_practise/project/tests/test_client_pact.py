import os

import requests
from pactman import Consumer, Provider


def test_get_user_pact():
    os.makedirs('./pact', exist_ok=True)
    pact = Consumer('UserClient').has_pact_with(
        Provider('UserService'), pact_dir='./pacts'
    )

    (
        pact.given('user with id 2 exists')
        .upon_receiving('a request for user 2')
        .with_request('GET', '/users/2')
        .will_respond_with(200, body={'id': 2, 'first_name': 'Janet'})
    )

    (
        pact.given('no users in database')
        .upon_receiving('a request for no users')
        .with_request('POST', '/users/', body={'name': 'Janet', 'job': 'Leader'})
        .will_respond_with(201, body={'name': 'Janet', 'job': 'Leader'})
    )

    with pact:
        result = requests.get(f'http://localhost:{pact.port}/users/2').json()
        result_1 = requests.post(
            f'http://localhost:{pact.port}/users/',
            json={'name': 'Janet', 'job': 'Leader'}
        ).json()

    assert result == {'id': 2, 'first_name': 'Janet'}
    assert result_1 == {'name': 'Janet', 'job': 'Leader'}
