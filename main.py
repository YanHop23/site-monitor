#!/usr/bin/env python3
import requests


domain = "google.com/nothere"
link = f"https://{domain}/"


def fill_dict(ok, status_code, total_seconds, finalDomain, err):
    result = {
             "ok": False,
             "status_code": None, 
             "response_time": None, 
             "final_url": link, 
             "error": None,
         }
    result["ok"] = ok
    result["status_code"] = status_code
    result["response_time"] = round(total_seconds, 3)
    result["final_url"] = finalDomain
    result["error"] = err
    print(result)

def check_site(url):
    
    try:
        r = requests.get(url, timeout=5)
        finalDomain = r.url.split("//")[-1].split("/")[0].removeprefix('www.')
        r.raise_for_status()
        fill_dict(r.status_code, r.status_code, r.elapsed.total_seconds(), finalDomain)
        

        print(f"Час відповіді: {r.elapsed.total_seconds():.3f}, статус код {r.status_code}")
        if domain != finalDomain:
             print("Відбувся редирект на інший ресурс!")    
        
    except requests.exceptions.HTTPError as err:
        print(f"HTTP помилка: {err}. Статус: {err.response.status_code}")
        fill_dict(r.status_code, r.status_code, r.elapsed.total_seconds(), finalDomain, err)

    except requests.exceptions.SSLError as err:
        print("Помилка ssl")
        fill_dict(r.status_code, r.status_code, r.elapsed.total_seconds(), finalDomain, err)

    except requests.exceptions.ConnectionError as err:
        print("Помилка з'єднання: Потрібно перевіритти підключення до мережі або посилання")
        fill_dict(r.status_code, r.status_code, r.elapsed.total_seconds(), finalDomain, err)

    except requests.exceptions.Timeout as err:
        print("Час очікування минув")
        fill_dict(r.status_code, r.status_code, r.elapsed.total_seconds(), finalDomain, err)

    except requests.exceptions.TooManyRedirects as err:
        print("Помилка конфігурації сервера(Цикл редіректів)")
        fill_dict(r.status_code, r.status_code, r.elapsed.total_seconds(), finalDomain, err)

    except requests.exceptions.RequestException as err:
        print(f"Непередбачена помилка запиту: {err}")
        fill_dict(r.status_code, r.status_code, r.elapsed.total_seconds(), finalDomain, err)

check_site(link)