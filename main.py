#!/usr/bin/env python3
import requests

link = 'https://expired.badssl.com'

def check_site(url):
    try:
        r = requests.get(url, timeout=5)
        r.raise_for_status()
        print(f"Час відповіді: {r.elapsed.seconds()}, статус код {r.status_code}")
    except requests.exceptions.HTTPError as err:
        print(f"HTTP помилка: {err}. Статус: {err.response.status_code}")
    except requests.exceptions.SSLError:
        print("Помилка ssl")
    except requests.exceptions.ConnectionError:
        print("Помилка з'єднання: Потрібно перевіритти підключення до мережі або посилання")
    except requests.exceptions.Timeout:
        print("Час очікування минув")
    except requests.exceptions.RequestException as err:
        print(f"Непередбачена помилка запиту: {err}")

check_site(link)