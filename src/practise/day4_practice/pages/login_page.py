from playwright.sync_api import Locator, expect

from practise.day4_practice.config import BASE_URL
from practise.day4_practice.pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME: Locator = '#username'
    PASSWORD: Locator = '#password'
    LOGIN: Locator = '#login'
    MESSAGE: Locator = '#msg'

    def open(self):
        self.page.goto(BASE_URL)
        return self

    def login(self):
        self.page.locator(self.USERNAME).fill('admin')
        self.page.locator(self.PASSWORD).fill('secret')
        self.page.locator(self.LOGIN).click()
        return self

    def message(self):
        return self.page.locator(self.MESSAGE)
