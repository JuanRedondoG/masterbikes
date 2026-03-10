import pytest
from django.contrib.auth import get_user_model

@pytest.mark.django_db
def test_arriendo_fecha_invalida(client, usuario_cliente):
    client.post("/usuarios/login/", {"username":"cliente1","password":"12345"})
    payload = {"producto": 1, "fecha_inicio": "2025-10-10", "fecha_fin": "2025-10-05"}
    r = client.post("/arriendos/nuevo/", payload)
    # debe rechazar (200 con errores de formulario o 400)
    assert r.status_code in (200, 400)
    assert b"fecha" in r.content.lower()
