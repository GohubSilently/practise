from selenium import webdriver
from selenium.webdriver.remote.webdriver import WebDriver
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.firefox.service import Service


class DriverFactory:
    @staticmethod
    def create(driver_name: str) -> WebDriver:
        driver_name = driver_name.lower()
        if driver_name == 'firefox':
            options = webdriver.FirefoxOptions()
            options.add_argument('--headless')
            return webdriver.Firefox(
                service=Service(executable_path=GeckoDriverManager().install()),
                options=options
            )
        raise ValueError(f'Неизвестный браузер: {driver_name}')


class DriverManager:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.driver = None
        return cls._instance

    def get_driver(self, browser_name: str) -> WebDriver:
        if self.driver is None:
            self.driver = DriverFactory.create(browser_name)
        return self.driver

    def quit(self):
        if self.driver is not None:
            self.driver.quit()
            self.driver = None


firefox = DriverManager()
