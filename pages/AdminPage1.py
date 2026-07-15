from pages.BasePage import BasePage
from pages.Locators import AdminLocators

class AdminPage1(BasePage):

    def click_admin(self):

        self.click(
            AdminLocators.ADMIN_MENU
        )

    def admin_page_visible(self):

        return self.is_displayed(
            AdminLocators.ADMIN_HEADER
        )