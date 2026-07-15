from config.browser import Browser
from utilities.ReadConfig import ReadConfig


class DriverFactory:

    driver = None

    @staticmethod
    def get_driver(browser):

        if DriverFactory.driver is None:

            DriverFactory.driver = Browser.get_driver(browser)

            DriverFactory.driver.implicitly_wait(
                ReadConfig.implicit_wait()
            )

            DriverFactory.driver.maximize_window()

        return DriverFactory.driver

    @staticmethod
    def quit_driver():

        if DriverFactory.driver:

            DriverFactory.driver.quit()

            DriverFactory.driver = None