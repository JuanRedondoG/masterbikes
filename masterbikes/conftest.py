import pytest
from django.contrib.auth import get_user_model

@pytest.fixture
def usuario_cliente(db):
    User = get_user_model()
    return User.objects.create_user(
        username="cliente1",
        password="12345",
        rut="99999999-9",   # usa un RUT único en tu modelo
        email="cliente1@example.com",
    )
