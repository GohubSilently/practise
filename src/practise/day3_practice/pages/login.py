from selenium.webdriver.support import expected_conditions as EC

from practise.day3_practice.base import BasePage
from practise.day3_practice.config import BASE_URL


class LoginPage(BasePage):
    USERNAME = ('id', 'username')
    PASSWORD = ('id', 'password')
    LOGIN_BUTTON = ('id', 'login')
    MESSAGE = ('id', 'msg')

    def open(self):
        self.driver.get(BASE_URL)
        return self

    def login(self, username: str, password: str):
        self.driver.find_element(*self.USERNAME).send_keys(username)
        self.driver.find_element(*self.PASSWORD).send_keys(password)
        self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON)).click()
        return self

    def welcome_message(self):
        self.wait.until(EC.text_to_be_present_in_element(self.MESSAGE, 'welcome'))
        return self.driver.find_element(*self.MESSAGE).text
