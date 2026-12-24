# ---------- 1. Фикстуры: scope + yield (setup/teardown) ----------

# Файл: test_fixtures.py

import pytest


@pytest.fixture(scope="module")

def db():

    """module-scope: создаётся один раз на модуль, yield — точка teardown."""

    print("\n[setup] открываю соединение с БД")

    conn = {"connected": True}

    yield conn                              # тест получает conn

    print("[teardown] закрываю соединение") # выполнится всегда, даже при падении


@pytest.fixture

def user(db):                               # фикстура зависит от db (scope шире — можно)

    return {"id": 1, "name": "anna"}


def test_one(db, user):                     # запрашиваем фикстуры по имени

    assert db["connected"] is True

    assert user["name"] == "anna"


def test_two(db):

    assert db["connected"] is True          # тот же conn, что в test_one (scope=module)


# Запуск: pytest test_fixtures.py -s   (флаг -s показывает print)