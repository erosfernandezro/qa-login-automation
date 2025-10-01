from src.PageObject.Page import HomePage
from src.TestBase.WebDriverSetup import WebDriverSetup
from src.PageObject.Page.HomePage import HomePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest
import logging

class Test_login_page(WebDriverSetup):
    username_success = 'tomsmith'
    password_success = 'SuperSecretPassword!' 

    username_fail = 'Incorrecttomsmithh'
    password_fail = 'IncorrectSecretPassword!' 

    @pytest.mark.logout
    def test_login_and_logout(self): #Objetivo: Verificar ingreso exitoso y salida del sitio
        driver = self.driver
        driver.get(HomePage.get_base_url())
        home_page = HomePage(driver)
        WebDriverWait(driver, 5).until(lambda d: home_page.get_user())
        home_page.sing_up(self.username_success, self.password_success)
        home_page.sing_click()
        WebDriverWait(driver, 5).until(lambda d: "/secure" in d.current_url)
        assert "/secure" in driver.current_url, "❌ ERROR: No se pudo acceder a la página"
        print("✅ Acceso correcto a la página")
        home_page.out_click()
        WebDriverWait(driver, 5).until(lambda d: "/secure" not in d.current_url)
        assert "/secure" not in driver.current_url, "ERROR: El usuario sigue teniendo acceso a la página después del logout"
        print("✅ Salida correcta de la página")

    @pytest.mark.success
    def test_login_success(self): #Objetivo: Verificar ingreso exitoso al sitio
        driver = self.driver
        driver.get(HomePage.get_base_url())
        home_page = HomePage(driver)
        WebDriverWait(driver, 5).until(lambda d: home_page.get_user())
        home_page.sing_up(self.username_success, self.password_success)
        home_page.sing_click()
        WebDriverWait(driver, 5).until(lambda d: "/secure" in d.current_url)
        driver.save_screenshot('./test_login_success.png')
        assert "/secure" in driver.current_url #verificamos el acceso

    @pytest.mark.fail
    def test_login_fail_user(self): #Objetivo: Verificar mensaje de error cuando el usuario este mal
        driver = self.driver
        driver.get(HomePage.get_base_url())
        home_page = HomePage(driver)
        WebDriverWait(driver, 5).until(lambda d: home_page.get_user())
        home_page.sing_up(self.username_fail, self.password_success)  # usuario incorrecta
        home_page.sing_click()
        message = WebDriverWait(driver, 5).until(lambda d: home_page.get_message())
        message = home_page.get_message()
        print("Mensaje obtenido:", message)
        driver.save_screenshot('./test_login_fail-user.png')
        #assert "Your username is invalid!" in message 
        assert "/secure" not in driver.current_url #verificamos el NO acceso
    
    @pytest.mark.fail
    def test_login_fail_password(self): #Objetivo: Verificar mensaje de error cuando la clave este mal
        driver = self.driver
        driver.get(HomePage.get_base_url())
        home_page = HomePage(driver)
        WebDriverWait(driver, 5).until(lambda d: home_page.get_user())
        home_page.sing_up(self.username_success, self.password_fail)  # clave incorrecta
        home_page.sing_click()
        message = WebDriverWait(driver, 5).until(lambda d: home_page.get_message())
        message = home_page.get_message()
        print("Mensaje obtenido:", message)
        driver.save_screenshot('./test_login_fail-pass.png')
        #assert "Your password is invalid!" in message
        assert "/secure" not in driver.current_url #verificamos el NO acceso
    
    @pytest.mark.fail
    def test_login_fail(self): #Objetivo: Verificar mensaje de error cuando no haya datos
        driver = self.driver
        driver.get(HomePage.get_base_url())
        home_page = HomePage(driver)
        WebDriverWait(driver, 5).until(lambda d: home_page.get_user())
        home_page.sing_up("", "")  # campos vacios
        home_page.sing_click()
        message = WebDriverWait(driver, 5).until(lambda d: home_page.get_message())
        message = home_page.get_message()
        print("Mensaje obtenido:", message)
        driver.save_screenshot('./test_login_fail-emt.png')
        #assert "Your password is invalid!" in message
        assert "/secure" not in driver.current_url #verificamos el NO acceso