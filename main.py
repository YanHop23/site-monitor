#!/usr/bin/env python3
from urllib.parse import urlparse

import requests


def normalize_host(url):
    host = urlparse(url).hostname or ""
    return host.removeprefix("www.")


def make_result(
    ok=False,
    status_code=None,
    response_time_ms=None,
    final_url=None,
    redirected=False,
    error=None,
):
    return {
        "ok": ok,
        "status_code": status_code,
        "response_time_ms": response_time_ms,
        "final_url": final_url,
        "redirected": redirected,
        "error": str(error) if error else None,
    }


def check_site(url):
    try:
        r = requests.get(url, timeout=5)
        r.raise_for_status()
        redirected = normalize_host(url) != normalize_host(r.url)
        return make_result(
            ok=not redirected,
            status_code=r.status_code,
            response_time_ms=round(r.elapsed.total_seconds() * 1000),
            final_url=r.url,
            redirected=redirected,
        )

    except requests.exceptions.HTTPError as err:
        return make_result(
            status_code=err.response.status_code,
            response_time_ms=round(err.response.elapsed.total_seconds() * 1000),
            final_url=err.response.url,
            error=err,
        )

    except requests.exceptions.SSLError as err:
        return make_result(error=f"Помилка SSL: {err}")

    except requests.exceptions.Timeout as err:
        return make_result(error=f"Час очікування минув: {err}")

    except requests.exceptions.ConnectionError as err:
        return make_result(error=f"Помилка з'єднання: {err}")

    except requests.exceptions.TooManyRedirects as err:
        return make_result(error=f"Цикл редіректів: {err}")

    except requests.exceptions.RequestException as err:
        return make_result(error=f"Непередбачена помилка: {err}")


if __name__ == "__main__":
    test_urls = [
        "https://google.com",
        "https://httpbin.org/get",
        "https://google.com/nothere",
        "https://expired.badssl.com/",
        "https://thisdomaindoesnotexist12345.com",
        "https://httpbin.org/delay/10",
        "http://10.255.255.1",
    ]
    for link in test_urls:
        print(link, "->", check_site(link))