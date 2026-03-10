from django.test import TestCase

# Create your tests here.
from django.test import TestCase
from django.urls import reverse

class UsuarioTests(TestCase):
    def test_pagina_login_responde(self):
        response = self.client.get(reverse('login'))  # Usa el name de tu url de login
        self.assertEqual(response.status_code, 200)