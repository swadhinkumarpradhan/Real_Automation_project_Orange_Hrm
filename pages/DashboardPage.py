from pages.BasePage import BasePage
from pages.Locators import DashboardLocators

class DashboardPage(BasePage):

    def dashboard_visible(self):

        return self.is_displayed(
            DashboardLocators.DASHBOARD_TEXT
        )

    def logout(self):

        self.click(
            DashboardLocators.PROFILE_ICON
        )

        self.click(
            DashboardLocators.LOGOUT
        )