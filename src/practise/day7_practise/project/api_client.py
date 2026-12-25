import requests


class ApiClient:
    base_url = 'https://reqres.in/api'
    wiremock_url = 'http://localhost:8080'

    def __init__(self, api_key: str) -> None:
        self.session = requests.Session()
        self.session.headers.update({'x-api-key': api_key})

    def get_user(self, user_id: int) -> requests.Response:
        return self.session.get(
            url=f'{self.base_url}/users/{user_id}',
            timeout=10
        )


    def list_users(self, page: int = 1) -> requests.Response:
        return self.session.get(
            url=f'{self.base_url}/users',
            params={'page': page},
            timeout=10
        )


    def create_user(self, name: str, job: str) -> requests.Response:
        return self.session.post(
            url=f'{self.base_url}/users',
            json={'name': name, 'job': job},
            timeout=10
        )


    def login(self, email: str, password: str) -> requests.Response:
            return self.session.post(
                url=f'{self.base_url}/login',
                json={'email': email, 'password': password},
                timeout=10
            )


    def close(self) -> None:
        self.session.close()
