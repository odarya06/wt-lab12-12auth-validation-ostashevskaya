#!/usr/bin/env python3
"""Скриншоты страниц WT-12 с прохождением сценариев авторизации."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cdp_shot import Chrome

BASE = Path(__file__).resolve().parents[2]
OUT = BASE / "docs" / "screenshots"
OUT.mkdir(parents=True, exist_ok=True)
URL = "http://localhost:5200"

FILL_AND_SUBMIT = """
(() => {
  document.querySelector('#Login').value = %s;
  document.querySelector('#Password').value = %s;
  document.querySelector('form').submit();
  return true;
})()
"""


def submit(chrome, login, password):
    chrome.evaluate(FILL_AND_SUBMIT % (repr(login), repr(password)))
    chrome.wait_ready()
    time.sleep(0.6)


chrome = Chrome()
try:
    chrome.open(f"{URL}/")
    chrome.screenshot(str(OUT / "ui-01-home.png"), full=True)
    print("ui-01-home")

    chrome.open(f"{URL}/Products")
    chrome.screenshot(str(OUT / "ui-02-products.png"), full=True)
    print("ui-02-products")

    chrome.open(f"{URL}/Login")
    chrome.screenshot(str(OUT / "ui-03-login.png"), full=True)
    print("ui-03-login")

    submit(chrome, "", "")
    chrome.screenshot(str(OUT / "ui-04-empty-form.png"), full=True)
    print("ui-04-empty-form")

    submit(chrome, "ab", "123")
    chrome.screenshot(str(OUT / "ui-05-short-credentials.png"), full=True)
    print("ui-05-short-credentials")

    submit(chrome, "student", "9999")
    chrome.screenshot(str(OUT / "ui-06-wrong-password.png"), full=True)
    print("ui-06-wrong-password")

    submit(chrome, "student", "1234")
    print("after login:", chrome.evaluate("location.pathname"))
    chrome.open(f"{URL}/Profile")
    chrome.screenshot(str(OUT / "ui-07-profile.png"), full=True)
    print("ui-07-profile")

    chrome.evaluate("document.querySelector('form').submit()")
    chrome.wait_ready()
    time.sleep(0.6)
    print("after logout:", chrome.evaluate("location.pathname"))
    chrome.screenshot(str(OUT / "ui-08-after-logout.png"), full=True)
    print("ui-08-after-logout")

    chrome.open(f"{URL}/Profile")
    print("anonymous /Profile ->", chrome.evaluate("location.pathname"))
    chrome.screenshot(str(OUT / "ui-09-profile-redirect.png"), full=True)
    print("ui-09-profile-redirect")
finally:
    chrome.close()
