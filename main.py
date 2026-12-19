#!/usr/bin/env python3
import requests


domain = "httpbin.org"
link = f"https://{domain}/redirect/31"


def check_site(url):
    try:
        r = requests.get(url, timeout=5)
        r.raise_for_status()
        print(f"Час відповіді: {r.elapsed.total_seconds():.3f}, статус код {r.status_code}")
        
        finalDomain = r.url.split("//")[-1].split("/")[0].removeprefix('www.')
        if domain != finalDomain:
             print("Відбувся редирект на інший ресурс!")    
        
    except requests.exceptions.HTTPError as err:
        print(f"HTTP помилка: {err}. Статус: {err.response.status_code}")
    except requests.exceptions.SSLError:
        print("Помилка ssl")
    except requests.exceptions.ConnectionError:
        print("Помилка з'єднання: Потрібно перевіритти підключення до мережі або посилання")
    except requests.exceptions.Timeout:
        print("Час очікування минув")
    except requests.exceptions.TooManyRedirects:
            print("Помилка конфігурації сервера(Цикл редіректів)")
    except requests.exceptions.RequestException as err:
        print(f"Непередбачена помилка запиту: {err}")

check_site(link)