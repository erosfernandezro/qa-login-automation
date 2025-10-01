from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

url = "https://the-internet.herokuapp.com/login"

class HomePage:
    def __init__(self, driver):
        self.driver = driver
        self.user = "username"
        self.passw = "password"
        self.btnLogin = "radius"
        self.alerterr = 'flash'
        self.logout = '//*[@id="content"]/div/a'

    def get_user(self):
        return self.driver.find_element(By.ID, self.user)       
    def get_passw(self):
        return self.driver.find_element(By.ID, self.passw)
    def get_btnLogin(self):
        return self.driver.find_element(By.CLASS_NAME, self.btnLogin)
    def get_alert_err(self):
        return self.driver.find_element(By.ID, self.alerterr)
    def get_btnLogout(self):
        return self.driver.find_element(By.XPATH, self.logout)

    def sing_up(self, username, password):
        self.get_user().send_keys(username)
        self.get_passw().send_keys(password)
    def sing_click(self):
        self.get_btnLogin().click()
    def out_click(self):
        self.get_btnLogout().click()


    def get_message(self):
        return self.get_alert_err().text
    
    @staticmethod
    def get_base_url():
        return url