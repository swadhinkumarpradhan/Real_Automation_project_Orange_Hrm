from pages.LoginPage import LoginPage
from pages.DashboardPage import DashboardPage
from utilities.ReadConfig import ReadConfig
from utilities.Logger import LogGenerator

log = LogGenerator.get_logger()


class TestLogin:

    def test_valid_login(self, setup):

        driver = setup

        log.info("Opening Login Page")

        login = LoginPage(driver)

        login.login(
            ReadConfig.get_username(),
            ReadConfig.get_password()
        )

        dashboard = DashboardPage(driver)

        assert dashboard.dashboard_visible()

        log.info("Login Successful")