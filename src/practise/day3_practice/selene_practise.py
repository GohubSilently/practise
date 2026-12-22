import urllib.parse
from selene import browser, have
from selenium.webdriver.firefox.options import Options as FirefoxOptions


DEMO_HTML = """
<html><body>
  <input id="username">
  <input id="password">
  <button id="login" onclick="setTimeout(function(){document.getElementById('msg').innerText='welcome';}, 1500)">Go</button>
  <div id="msg"></div>
</body></html>
"""
DEMO_URL = "data:text/html;charset=utf-8," + urllib.parse.quote(DEMO_HTML)

browser.config.driver_name = 'firefox'
browser.config.driver_options = FirefoxOptions()
browser.config.timeout = 6

browser.open(DEMO_URL)
browser.element('#username').type('admin')
browser.element('#password').type('secret')
browser.element('#login').click()
browser.element('#msg').should(have.text('welcome'))
browser.quit()
