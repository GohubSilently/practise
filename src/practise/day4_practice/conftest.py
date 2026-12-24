import pytest
from playwright.sync_api import Page

from practise.day4_practice.pages.login_page import LoginPage


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {**browser_context_args, "viewport": {"width": 1280, "height": 720}}

@pytest.fixture
def login_page(page: Page):
    login_page = LoginPage(page)
    login_page.open().login()
    return login_page
