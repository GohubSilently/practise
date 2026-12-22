from practise.day3_practice.components.header import Header


class DashboardPage:
    def __init__(self, driver):
        self.driver = driver
        self.header = Header(self.driver)

    def click_logout(self):
        self.header.click_logout()
