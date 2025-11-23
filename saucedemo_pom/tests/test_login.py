from pages.login_page import LoginPage

def test_login_success(driver):
    page = LoginPage(driver)
    page.login("standard_user", "secret_sauce")
    assert "inventory.html" in driver.current_url

def test_login_wrong_password(driver):
    page = LoginPage(driver)
    page.login("standard_user", "wrongpass")
    assert "Epic sadface: Username and password do not match" in page.get_error_message()

def test_login_wrong_username(driver):
    page = LoginPage(driver)
    page.login("wrong_user", "secret_sauce")
    assert "Epic sadface: Username and password do not match" in page.get_error_message()

def test_login_both_wrong(driver):
    page = LoginPage(driver)
    page.login("abc", "123")
    assert "Epic sadface: Username and password do not match" in page.get_error_message()

def test_login_empty_username(driver):
    page = LoginPage(driver)
    page.login("", "secret_sauce")
    assert "Epic sadface: Username is required" in page.get_error_message()

def test_login_empty_password(driver):
    page = LoginPage(driver)
    page.login("standard_user", "")
    assert "Epic sadface: Password is required" in page.get_error_message()