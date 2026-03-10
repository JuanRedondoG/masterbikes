import pytest

@pytest.mark.django_db
def test_creacion_producto_bloqueada_a_anonimo(client):
    r = client.post("/productos/crear/", {"nombre":"X","precio":1000,"stock":5})
    assert r.status_code in (301, 302)  # redirige a login o 403 según tu implementación
