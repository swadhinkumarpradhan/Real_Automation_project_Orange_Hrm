from pages.LoginPage import LoginPage
from pages.DashboardPage import DashboardPage
from utilities.ReadConfig import ReadConfig


class TestLogout:

    def test_logout(self, setup):

        driver = setup

        login = LoginPage(driver)

        login.login(
            ReadConfig.get_username(),
            ReadConfig.get_password()
        )

        dashboard = DashboardPage(driver)

        assert dashboard.dashboard_visible()

        dashboard.logout()

        assert "login" in driver.current_url.lower()