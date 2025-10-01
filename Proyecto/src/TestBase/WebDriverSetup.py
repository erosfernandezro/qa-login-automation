import unittest
from selenium import webdriver
import urllib3

class WebDriverSetup(unittest.TestCase):
    def setUp(self):
        urllib3.disable_warnings(urllib3.exceptions.InsecurePlatformWarning)
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
    def tearDown(self):
        if self.driver is not None:
            self.driver.close()
            self.driver.quit()
