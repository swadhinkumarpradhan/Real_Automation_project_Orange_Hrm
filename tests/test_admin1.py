from pages.LoginPage import LoginPage
from pages.DashboardPage import DashboardPage
from pages.AdminPage1 import AdminPage1

from utilities.ReadConfig import ReadConfig


class test_admin1:

    def test_open_admin_page(self, setup):

        driver = setup

        login = LoginPage(driver)

        login.login(
            ReadConfig.get_username(),
            ReadConfig.get_password()
        )

        dashboard = DashboardPage(driver)

        assert dashboard.dashboard_visible()

        admin = AdminPage1(driver)

        admin.click_admin()

        assert admin.admin_page_visible()