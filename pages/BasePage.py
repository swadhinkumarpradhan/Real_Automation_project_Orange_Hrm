from selenium.webdriver.common.by import By
from utilities.WaitUtils import WaitUtils


class BasePage:

    def __init__(self, driver):

        self.driver = driver

    def click(self, locator):
        element = WaitUtils.wait_clickable(self.driver, locator)
        if element:
            element.click()

    def type(self, locator, value):
        element = WaitUtils.wait_for_element(self.driver, locator)
        if element:
            element.clear()
            element.send_keys(value)

    def get_text(self, locator):

        return WaitUtils.wait_for_element(

            self.driver,

            locator

        ).text
    def is_displayed(self, locator):
        element = WaitUtils.wait_for_element(
        self.driver,
        locator
    )
        return element is not False

    def get_title(self):

        return self.driver.title

    def navigate(self, url):

        self.driver.get(url)

    def close(self):

        self.driver.quit()