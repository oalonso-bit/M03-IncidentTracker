from django.contrib.staticfiles.testing import StaticLiveServerTestCase
from selenium.webdriver.firefox.webdriver import WebDriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.common.by import By
import os

class SecurityRegressionTests(StaticLiveServerTestCase):
    fixtures = ['testdb.json'] # [cite: 41]

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        opts = Options()
        opts.add_argument("--headless") # Requisit per a CI/CD [cite: 58, 91, 141]
        
        # Intentem instanciar el driver
        try:
            cls.selenium = WebDriver(options=opts)
            cls.selenium.implicitly_wait(10) # [cite: 60, 93]
        except Exception as e:
            print(f"Error carregant WebDriver: {e}")
            raise

    @classmethod
    def tearDownClass(cls):
        if hasattr(cls, 'selenium'):
            cls.selenium.quit()
        super().tearDownClass()

    def test_role_restriction(self):
        """AUDITORIA: L'analista no ha d'entrar a /admin/""" [cite: 66]
        # 1. Anar al login
        self.selenium.get('%s%s' % (self.live_server_url, '/admin/login/')) # [cite: 67]
        
        # 2. Login amb l'usuari del JSON [cite: 68]
        username_input = self.selenium.find_element(By.NAME, "username")
        username_input.send_keys("analista1")
        
        password_input = self.selenium.find_element(By.NAME, "password")
        password_input.send_keys("la_teva_contrasenya_real") # Posa la pass de l'analista1
        
        self.selenium.find_element(By.CSS_SELECTOR, "input[type='submit']").click()
        
        # 3. Intentar forçar URL d'admin [cite: 72]
        self.selenium.get('%s%s' % (self.live_server_url, '/admin/'))
        
        # 4. ASSERT: Si no és staff, Django el redirigirà o mostrarà login, 
        # però NO el títol d'administració[cite: 73].
        actual_title = self.selenium.title
        self.assertNotIn("Site administration", actual_title, "SEGURETAT: L'analista ha entrat a l'admin!")
