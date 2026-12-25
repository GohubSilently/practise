import responses
from responses import matchers

from practise.day7_practise.project.api_client import ApiClient
from practise.day7_practise.project.models import (
    CreateUserResponse,
    SingleUserResponse
)


@responses.activate
def test_get_user(client: ApiClient):
    mock_body = {
        'data': {
            'id': 2,
            'email': 'janet.weaver@reqres.in',
            'first_name': 'Janet',
            'last_name': 'Weaver',
            'avatar': 'https://reqres.in/img/faces/2-image.jpg',

        }
    }
    responses.get(
        url=f'{client.base_url}/users/{mock_body["data"]["id"]}',
        json=mock_body,
        status=200
    )
    response = client.get_user(user_id=mock_body["data"]["id"])
    assert response.status_code == 200
    user_resp = SingleUserResponse.model_validate(response.json())
    assert user_resp.data.first_name == 'Janet'


@responses.activate
def test_get_user_404(client: ApiClient):
    responses.get(
        url=f'{client.base_url}/users/22',
        json={},
        status=404
    )
    response = client.get_user(user_id=22)
    assert response.status_code == 404


@responses.activate
def test_get_user_500(client: ApiClient):
    responses.get(
        url=f'{client.base_url}/users/22',
        json={},
        status=500
    )
    response = client.get_user(user_id=22)
    assert response.status_code == 500


@responses.activate
def test_create_user_calls(client: ApiClient):
    responses.post(
        url=f'{client.base_url}/users',
        json={
            'name': 'Janet',
            'job': 'Leader',
            'id': '5'
        },
        status=201,
        match=[matchers.json_params_matcher({
            'name': 'Janet',
            'job': 'Leader',
        })]
    )
    response = client.create_user(
        name='Janet',
        job='Leader'
    )
    assert response.status_code == 201
    user_resp = CreateUserResponse.model_validate(response.json())
    assert user_resp.name == 'Janet'
    assert user_resp.job == 'Leader'
    assert responses.calls[0].request.url == f'{client.base_url}/users'
    assert responses.calls[0].request.method == 'POST'
    assert len(responses.calls) == 1
