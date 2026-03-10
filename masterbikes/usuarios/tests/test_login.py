import pytest

@pytest.mark.django_db
def test_pagina_login_responde(client):
    resp = client.get("/usuarios/login/")
    assert resp.status_code == 200

@pytest.mark.django_db
def test_login_ok(client, usuario_cliente):
    resp = client.post("/usuarios/login/", {"username": "cliente1", "password": "12345"})
    # normalmente redirige al home o perfil
    assert resp.status_code in (302, 303)
