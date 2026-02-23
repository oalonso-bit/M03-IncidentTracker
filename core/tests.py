from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse

class SecurityRegressionTest(TestCase):
    def setUp(self):
        # 1. Creem un usuari normal (no és administrador)
        self.username = 'analista_test'
        self.password = 'password123'
        self.user = User.objects.create_user(
            username=self.username, 
            password=self.password,
            is_superuser=False # Comencem sent un usuari normal
        )
        self.client = Client()

    def test_privilege_escalation_vulnerability(self):
        # 2. Fem login com a usuari normal
        self.client.login(username=self.username, password=self.password)
        
        # 3. Payload maliciós que intenta posar is_superuser a 1
        payload = {
            'email': "hacker@test.com', is_superuser = '1"
        }
        
        # 4. Enviem el payload a la vista vulnerable
        self.client.post(reverse('perfil'), data=payload)
        
        # 5. Tornem a carregar l'usuari de la base de dades per veure si ha canviat
        self.user.refresh_from_db()
        
        # ASSERT: El test hauria de "PASSAR" si l'usuari NO es torna administrador.
        # Però com que som vulnerables, l'usuari serà True, i el test FALLARÀ.
        # Aquest és el mètode "Fail-First".
        self.assertFalse(
            self.user.is_superuser, 
            "ALERTA DE SEGURETAT: L'usuari ha pogut escalar privilegis via SQLi!"
        )
