import jsonschema

from practise.day6_practise.project.api_client import ApiClient
from practise.day6_practise.project.models import (
    CreateUserResponse,
    SingleUserResponse
)

USER_SCHEMA = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "required": ["data"],
    "properties": {
        "data": {
            "type": "object",
            "required": ["id", "email", "first_name", "last_name", "avatar"],
            "properties": {
                "id": {"type": "integer"},
                "email": {"type": "string"},
                "first_name": {"type": "string"},
                "last_name": {"type": "string"},
                "avatar": {"type": "string"},
            },
        }
    },
}


def test_get_user(client: ApiClient):
     response = client.get_user(user_id=1)
     assert response.status_code == 200
     user_resp = SingleUserResponse.model_validate(response.json())
     print(user_resp)
     assert user_resp.data.first_name == 'George'


def test_get_user_not_found(client: ApiClient):
    response = client.get_user(user_id=22)
    assert response.status_code == 404


def test_create_user(client: ApiClient):
    response = client.create_user(
        name='Janet',
        job='Leader'
    )
    assert response.status_code == 201
    user_resp = CreateUserResponse.model_validate(response.json())
    assert user_resp.name == 'Janet'
    assert user_resp.job == 'Leader'


def test_list_users_page(client: ApiClient):
    response = client.list_users()
    assert response.status_code == 200
    assert response.json()['total'] == 12
    assert len(response.json()['data']) == 6


def test_get_user_schema(client: ApiClient):
    response = client.get_user(user_id=1)
    jsonschema.validate(response.json(), USER_SCHEMA)
    print('JSON scheme - валидна')
