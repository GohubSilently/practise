class Header:
    LOGOUT = ('id', 'logout')
    def __init__(self, driver):
        self.driver = driver

    def click_logout(self):
        self.driver.find_element(*self.LOGOUT).click()