


class ApiClient:
    def login(self, user, password) -> dict:
        if password != 'secret':
            raise ValueError('Введен неверный пароль!')
        return {
            'token': 'abc',
            'user': user,
        }
