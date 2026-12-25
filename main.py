# ---------- 5. WireMock: стаб + верификация через админ-API ----------
# Требует запущенный WireMock. Подними его так:
#   docker run -d -p 8080:8080 wiremock/wiremock:3x
#   (или java -jar wiremock-standalone-3.x.jar --port 8080)

import requests
WM = "http://localhost:8080"
# 5a. Задаём стаб через POST /__admin/mappings
stub = {
    "request": {"method": "GET", "url": "/users/2"},
    "response": {
        "status": 200,
        "jsonBody": {"id": 2, "first_name": "Janet"},
        "headers": {"Content-Type": "application/json"},
    },
}
r = requests.post(f"{WM}/__admin/mappings", json=stub, timeout=10)
print(r.status_code)  # 201 — стаб создан


# 5b. Обычный запрос клиента теперь идёт в WireMock (реальный HTTP!)
resp = requests.get(f"{WM}/users/2", timeout=10)
print(resp.status_code, resp.json())  # 200 {'id': 2, 'first_name': 'Janet'}


# 5c. Верификация: сколько раз дёрнули эндпоинт
verify = {"method": "GET", "url": "/users/2"}
r = requests.post(f"{WM}/__admin/requests/count", json=verify, timeout=10)
print(r.json())  # {'count': 1} — проверили, что запрос реально был
