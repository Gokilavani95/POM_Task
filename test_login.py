import pytest

from POM_Task.Login_locators import *

@pytest.mark.validation
def test_field(driver):
    driver.get(Locators.login_url)
    login = Locators(driver)
    login.field_enabled()
    #Validating Fields are enabled
    assert login.field_enabled() == True
    print("Fields are enabled")

@pytest.mark.positive
def test_login_valid_logout(driver):
    driver.get(Locators.login_url)
    login = Locators(driver)
    login.enter_email("<valid username>")
    login.enter_password("<valid password>")
    login.signin()
    #to ignore the pop-up generated on run time
    login.popup_alert()
    assert driver.current_url == Locators.home_page_url
    print("Login Successful")
    #Logout the Application
    login.logout()
    WebDriverWait(driver, 10).until(EC.url_to_be(Locators.login_url))
    #To validate application logout
    assert driver.current_url == Locators.login_url
    print("Application Logout successful")

@pytest.mark.negative
def test_login_invalid_credentials(driver):
    driver.get(Locators.login_url)
    login = Locators(driver)
    login.enter_email("Test123")
    login.enter_password("123")
    login.signin()
    #to validate the error displayed to check it as wrong username
    assert login.error() is True
    print("Invalid credentials")


@pytest.mark.negative
def test_login_blank_credentials(driver):
    driver.get(Locators.login_url)
    login = Locators(driver)
    login.enter_email("")
    login.enter_password("")
    login.signin()
    # to validate the error displayed to check it as Blank field error
    assert login.error() is True
    print("Invalid credentials")
