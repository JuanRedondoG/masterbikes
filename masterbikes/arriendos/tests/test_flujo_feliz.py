import pytest
from django.contrib.auth import get_user_model

@pytest.mark.django_db
def test_arriendo_valido(client, usuario_cliente):
    client.post("/usuarios/login/", {"username":"cliente1","password":"12345"})
    # ajusta IDs/fields al modelo
    payload = {"producto": 1, "fecha_inicio": "2025-10-01", "fecha_fin": "2025-10-03"}
    r = client.post("/arriendos/nuevo/", payload, follow=False)
    assert r.status_code in (302, 303)  # redirige tras crear
