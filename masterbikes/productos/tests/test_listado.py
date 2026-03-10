import pytest

@pytest.mark.django_db
def test_productos_list_no_falla(client):
    r = client.get("/productos/")
    assert r.status_code == 200
    assert b"<html" in r.content.lower() 