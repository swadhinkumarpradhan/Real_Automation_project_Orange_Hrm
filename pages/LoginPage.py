from pages.BasePage import BasePage
from pages.Locators import LoginLocators


class LoginPage(BasePage):

    def enter_username(self, username):
        self.type(
            LoginLocators.USERNAME,
            username
        )

    def enter_password(self, password):
        self.type(
            LoginLocators.PASSWORD,
            password
        )

    def click_login(self):
        self.click(
            LoginLocators.LOGIN_BUTTON
        )

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    # NEW METHOD
    def invalid_login_message(self):
        return self.is_displayed(
            LoginLocators.INVALID_MESSAGE
        )