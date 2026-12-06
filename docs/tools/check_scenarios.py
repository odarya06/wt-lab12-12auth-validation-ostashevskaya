#!/usr/bin/env python3
"""Проверка сценариев авторизации и валидации WT-12 (без браузера)."""
import html
import re
import sys
import requests

BASE = "http://localhost:5200"


def token(html: str) -> str:
    match = re.search(r'name="__RequestVerificationToken" type="hidden" value="([^"]+)"', html)
    if not match:
        raise RuntimeError("Не найден antiforgery-токен")
    return match.group(1)


def show(label: str, response: requests.Response, needles: list[str]):
    text = html.unescape(response.text)
    status = response.status_code
    location = response.headers.get("Location", "")
    found = {needle: (needle in text) for needle in needles}
    print(f"\n=== {label} ===")
    print(f"HTTP {status}" + (f", Location: {location}" if location else ""))
    for needle, ok in found.items():
        print(f"  {'OK ' if ok else 'НЕТ'}  {needle}")
    return found


def main():
    session = requests.Session()

    page = session.get(f"{BASE}/Login")
    print(f"GET /Login -> HTTP {page.status_code}")

    # Сценарий 1: пустая форма.
    response = session.post(
        f"{BASE}/Login",
        data={"Login": "", "Password": "",
              "__RequestVerificationToken": token(page.text)},
    )
    show("Сценарий 1. Пустая форма", response,
         ["Введите логин", "Введите пароль"])
    page = response

    # Сценарий 2 и 3: короткие логин и пароль.
    response = session.post(
        f"{BASE}/Login",
        data={"Login": "ab", "Password": "123",
              "__RequestVerificationToken": token(page.text)},
    )
    show("Сценарий 2-3. Короткие логин и пароль", response,
         ["Логин должен содержать от 3 до 50 символов",
          "Пароль должен содержать не менее 4 символов"])
    page = response

    # Сценарий 4: неверные учётные данные.
    response = session.post(
        f"{BASE}/Login",
        data={"Login": "student", "Password": "9999",
              "__RequestVerificationToken": token(page.text)},
    )
    show("Сценарий 4. Неверный пароль", response,
         ["Неверный логин или пароль."])

    # Сценарий 5: успешный вход.
    page = session.get(f"{BASE}/Login")
    response = session.post(
        f"{BASE}/Login",
        data={"Login": "student", "Password": "1234",
              "__RequestVerificationToken": token(page.text)},
        allow_redirects=False,
    )
    show("Сценарий 5. Успешный вход", response, [])
    profile = session.get(f"{BASE}/Profile")
    show("GET /Profile после входа", profile, ["student", "Личный кабинет"])

    # Сценарий 6: выход.
    logout = session.post(
        f"{BASE}/Profile",
        data={"__RequestVerificationToken": token(profile.text)},
        allow_redirects=False,
    )
    show("Сценарий 6. Выход", logout, [])
    after = session.get(f"{BASE}/Profile", allow_redirects=False)
    show("GET /Profile после выхода", after, [])

    # Доступ без сессии.
    anonymous = requests.Session()
    guard = anonymous.get(f"{BASE}/Profile", allow_redirects=False)
    show("GET /Profile без авторизации", guard, [])

    ok = (
        logout.status_code == 302
        and after.status_code == 302
        and guard.status_code == 302
    )
    print("\nИТОГ:", "все ключевые проверки пройдены" if ok else "есть отклонения")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
