from pages.BasePage import BasePage
from pages.Locators import AdminLocators


class AdminPage(BasePage):

    def click_admin(self):

        self.click(
            AdminLocators.ADMIN_MENU
        )

    def enter_username(self, username):

        self.type(
            AdminLocators.USERNAME,
            username
        )

    def click_search(self):

        self.click(
            AdminLocators.SEARCH_BUTTON
        )

    def search_user(self, username):

        self.enter_username(username)

        self.click_search()

    
    def get_username(self):
        element = self.driver.find_element(*AdminLocators.RESULT_USERNAME)
        print("Text Found:", element.text)
        print("Outer HTML:", element.get_attribute("outerHTML"))
        return element.text