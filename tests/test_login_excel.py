import pytest

from pages.LoginPage import LoginPage
from pages.DashboardPage import DashboardPage
from utilities.ExcelUtils import ExcelUtils

excel_data = ExcelUtils.get_data(
    "testdata/LoginData.xlsx",
    "Sheet1"
)

@pytest.mark.parametrize(
    "username,password,expected",
    excel_data
)

def test_login_excel(
        setup,
        username,
        password,
        expected):

    driver = setup

    login = LoginPage(driver)

    login.login(username, password)

    dashboard = DashboardPage(driver)

    if expected == "Pass":

        assert dashboard.dashboard_visible()

    else:

        assert login.invalid_login_message()