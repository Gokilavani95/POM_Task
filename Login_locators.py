import driver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Locators:
    login_url = "https://www.zenclass.in/login"
    home_page_url = "https://www.zenclass.in/dashboard"
    def __init__(self, driver):
        self.driver = driver
        wait = WebDriverWait(self.driver, 10)
        self.email_field = (By.ID,':r1:')
        self.password_field = (By.ID,':r2:')
        self.signin_button = (By.XPATH,"//button[text()='Sign in']")
        self.username_error = (By.XPATH,"//p[text()='*Incorrect email!']")
        self.blank_field = (By.XPATH,"//p[text()='Email and password required!']")
        self.logout_expand = (By.ID,"profile-click-icon")
        self.logout_icon= (By.XPATH,"//div[text()='Log out']")
        self.popup = (By.CLASS_NAME,"custom-close-button")

    def field_enabled(self):
        wait=WebDriverWait(self.driver, 10)
        email = wait.until(EC.presence_of_element_located(self.email_field))
        #email = self.driver.find_element(*self.email_field)
        password = self.driver.find_element(*self.password_field)
        signin_btn = self.driver.find_element(*self.signin_button)
        return email.is_enabled() and password.is_enabled() and signin_btn.is_enabled()


    def enter_email(self,username):
        self.driver.find_element(*self.email_field).send_keys(username)

    def enter_password(self,password):
        self.driver.find_element(*self.password_field).send_keys(password)

    def signin(self):
        self.driver.find_element(*self.signin_button).click()

    def error(self):
        try:
            invalid_login = self.driver.find_element(*self.username_error)
            if invalid_login.is_displayed():
                return True
        except:
            pass

        try:
            blank_login = self.driver.find_element(*self.blank_field)
            if blank_login.is_displayed():
                return True
        except:
            pass

    def logout(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.presence_of_element_located(self.logout_expand)).click()
        self.driver.find_element(*self.logout_icon).click()

    def popup_alert(self):
        wait = WebDriverWait(self.driver, 10)
        try:
            wait.until(EC.presence_of_element_located(self.popup)).click()
        except:
            print("No popup")


