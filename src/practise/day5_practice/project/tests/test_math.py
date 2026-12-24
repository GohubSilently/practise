import pytest


@pytest.mark.parametrize(
    'a, b, expected',
    [
        (5, 5, 10),
        (-1, -1, -2),
        (10, -1, 9),
        pytest.param(
            0, 0, 0,
            marks=pytest.mark.skip(reason='Данное сложение не реализовано')
        ),
    ],
    ids=[
        'Положительные числа',
        'Отрицательные числа',
        'Положительное + отрицательное числа',
        'Сложение нулей'
    ]
)
def test_add(a, b, expected):
    assert a + b == expected
