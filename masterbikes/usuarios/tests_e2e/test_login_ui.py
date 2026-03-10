import pytest

BASE_URL = "http://127.0.0.1:8000"

@pytest.mark.playwright
def test_login_ui(page):
    page.goto(f"{BASE_URL}/usuarios/login/")
    page.fill('input[name="username"]', "cliente1")
    page.fill('input[name="password"]', "12345")
    page.click('button[type="submit"]')


    page.wait_for_load_state("networkidle")

    assert "/usuarios/cliente/perfil/" in page.url

    page.screenshot(path="reportes/ui_login_ok.png")