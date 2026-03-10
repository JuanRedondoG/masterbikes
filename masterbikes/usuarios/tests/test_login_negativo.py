import pytest

@pytest.mark.django_db
def test_login_invalido_muestra_error(client, usuario_cliente):
    r = client.post("/usuarios/login/", {"username": "cliente1", "password": "mal"})
    assert r.status_code == 200
    assert b"incorrect" in r.content.lower() or b"error" in r.content.lower()
