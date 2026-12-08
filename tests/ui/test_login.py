import pytest
from playwright.sync_api import expect
from pages.login_page import LoginPage


@pytest.mark.ui
@pytest.mark.smoke
def test_successful_login(page):
    login_page = LoginPage(page)
    login_page.open_login_page()
    login_page.login("standard_user", "secret_sauce")
    # Ждем появления заголовка каталога и проверяем URL
    expect(page.locator('[data-test="title"]')).to_have_text("Products")
    login_page.check_url("https://www.saucedemo.com/inventory.html")

@pytest.mark.ui
def test_locked_out_user_login(page):
    login_page = LoginPage(page)
    login_page.open_login_page()
    login_page.login("locked_out_user", "secret_sauce")
    login_page.check_error_text("Sorry, this user has been locked out.")
