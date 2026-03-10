import pytest

@pytest.mark.django_db
def test_protegida_redirige_a_login(client):
    r = client.get("/arriendos/", follow=False)
    assert r.status_code in (301, 302)
    assert "/usuarios/login/" in r["Location"]
