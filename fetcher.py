# fetcher.py
"""
Отвечает за HTTP-запросы к list-org.com.
Использует случайный User-Agent и соблюдает задержки между запросами.
"""

import time
import httpx
from fake_useragent import UserAgent
from config import HTTP_TIMEOUT

_ua = UserAgent()


def _headers() -> dict:
    """Возвращает заголовки с ротируемым User-Agent."""
    return {
        "User-Agent": _ua.random,
        "Accept-Language": "ru-RU,ru;q=0.9",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    }


def fetch(url: str, delay: float = 0.0) -> str | None:
    """
    Загружает страницу по URL.

    Args:
        url:   адрес страницы
        delay: пауза в секундах ПЕРЕД запросом (троттлинг)

    Returns:
        HTML-текст страницы или None при ошибке.
    """
    if delay > 0:
        time.sleep(delay)
    try:
        response = httpx.get(url, headers=_headers(), timeout=HTTP_TIMEOUT, follow_redirects=True)
        response.raise_for_status()
        return response.text
    except httpx.HTTPStatusError as e:
        print(f"[HTTP ошибка] {e.response.status_code} — {url}")
    except httpx.RequestError as e:
        print(f"[Ошибка соединения] {e} — {url}")
    return None