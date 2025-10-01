#sirve como un time.sleep pero mejor
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

#verificamos que cargo el user
WebDriverWait(driver, 5).until(lambda d: home_page.get_user())

#verificamos que se obtuvo acceso
WebDriverWait(driver, 5).until(lambda d: "/secure" in d.current_url)

#verificamos que no se obtuvo acceso
WebDriverWait(driver, 5).until(lambda d: "/secure" not in d.current_url)
