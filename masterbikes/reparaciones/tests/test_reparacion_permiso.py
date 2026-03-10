import pytest

@pytest.mark.django_db
def test_crear_reparacion_requiere_login(client):
    r = client.post("/reparaciones/nueva/", {"descripcion":"no frena"})
    assert r.status_code in (301, 302)  # redirige a login
