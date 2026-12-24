from playwright.sync_api import expect

from practise.day4_practice.pages import login_page


def test_login(login_page: login_page.LoginPage):
    expect(login_page.message()).to_have_text('Welcome')
