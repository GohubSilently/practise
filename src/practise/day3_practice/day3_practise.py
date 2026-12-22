from practise.day3_practice.factory import DriverManager
from practise.day3_practice.pages.login import LoginPage


def main():
    try:
        driver = DriverManager()
        firefox_driver = driver.get_driver('firefox')
        login_page = LoginPage(firefox_driver)
        login_page.open().login('admin', 'secret').welcome_message()
    finally:
        firefox_driver.quit()


if __name__ == '__main__':
    main()
