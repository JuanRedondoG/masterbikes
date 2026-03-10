import pytest
from django.contrib.auth import get_user_model

@pytest.mark.django_db
def test_login_staff_redirige_admin(client):
    U = get_user_model()
    staff = U.objects.create_user(username="admin1", password="12345", rut="88888888-8", is_staff=True)
    r = client.post("/usuarios/login/", {"username": "admin1", "password": "12345"})
    assert r.status_code in (302, 303)
    assert "/admin/" in r["Location"]
