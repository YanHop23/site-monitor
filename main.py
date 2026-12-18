#!/usr/bin/env python3
import requests

link = 'https://httpbin.org/get'

try:
    r = requests.get(link)
    r.raise_for_status()
    print(r.status_code)
except requests.exceptions.HTTPError as err:
    print(f"HTTP помилка: {err}. Статус: {err.response.status_code}")
except requests.exceptions.ConnectionError:
    print("Помилка з'єднання: Потрібно перевіритти підключення до мережі або посилання")
except requests.exceptions.Timeout:
    print("Час очікування минув")
except requests.exceptions.RequestException as err:
    print(f"Непередбачена помилка запиту: {err}")
