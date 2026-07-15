from selenium import webdriver

from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.microsoft import EdgeChromiumDriverManager

from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.firefox import GeckoDriverManager


class Browser:

    @staticmethod
    def get_driver(browser):

        browser = browser.lower()

        if browser == "chrome":

            return webdriver.Chrome(
                service=Service(
                    ChromeDriverManager().install()
                )
            )

        elif browser == "edge":

            return webdriver.Edge(
                service=EdgeService(
                    EdgeChromiumDriverManager().install()
                )
            )

        elif browser == "firefox":

            return webdriver.Firefox(
                service=FirefoxService(
                    GeckoDriverManager().install()
                )
            )

        else:
            raise Exception("Browser Not Supported")