# ---------- 3. Page Object Model + явные ожидания ----------

import urllib.parse

from selenium import webdriver

from selenium.webdriver.common.by import By

from selenium.webdriver.support.ui import WebDriverWait

from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.firefox.options import Options


# Локальная демо-страница: кнопка добавляет текст "welcome" с задержкой 1.5 c —

# имитация AJAX, чтобы показать работу явного ожидания

DEMO_HTML = """

<html><body>

  <input id="username">

  <input id="password">

  <button id="login" onclick="setTimeout(function(){document.getElementById('msg').innerText='welcome';}, 5000)">Go</button>

  <div id="msg"></div>

</body></html>

"""

DEMO_URL = "data:text/html," + urllib.parse.quote(DEMO_HTML)



class BasePage:

    def __init__(self, driver):

        self.driver = driver

        self.wait = WebDriverWait(driver, 10)   # таймаут по умолчанию



class LoginPage(BasePage):

    USERNAME = (By.ID, "username")

    PASSWORD = (By.ID, "password")

    LOGIN_BTN = (By.ID, "login")

    MSG = (By.ID, "msg")


    def open(self):

        self.driver.get(DEMO_URL)

        return self


    def login(self, username: str, password: str):

        self.driver.find_element(*self.USERNAME).send_keys(username)

        self.driver.find_element(*self.PASSWORD).send_keys(password)

        # явное ожидание: ждём, пока кнопка станет кликабельной

        self.wait.until(EC.element_to_be_clickable(self.LOGIN_BTN)).click()

        return self                              # fluent-API


    def welcome_message(self) -> str:

        # явное ожидание появления текста "welcome" (сработает через ~1.5 c)

        self.wait.until(EC.text_to_be_present_in_element(self.MSG, "welcome"))

        return self.driver.find_element(*self.MSG).text



opts = Options()

# opts.add_argument("--headless")

driver = webdriver.Firefox(options=opts)

try:

    page = LoginPage(driver)

    page.open().login("admin", "secret")

    print(page.welcome_message())   # welcome

finally:

    driver.quit()