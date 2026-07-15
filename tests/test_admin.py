import pytest

from pages.LoginPage import LoginPage
from pages.DashboardPage import DashboardPage
from pages.AdminPage import AdminPage
from utilities.ReadConfig import ReadConfig


class TestAdmin:

    def test_search_admin_user(self, setup):

        driver = setup

        login = LoginPage(driver)

        login.login(
            ReadConfig.get_username(),
            ReadConfig.get_password()
        )

        dashboard = DashboardPage(driver)

        assert dashboard.dashboard_visible()

        admin = AdminPage(driver)

        admin.click_admin()
        admin.search_user("Admin")
        print("Username Found :", admin.get_username())
        assert admin.get_username() == "Admin"
