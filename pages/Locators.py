from selenium.webdriver.common.by import By

class LoginLocators:

    USERNAME = (By.NAME, "username")

    PASSWORD = (By.NAME, "password")

    LOGIN_BUTTON = (By.XPATH, "//button[@type='submit']")

    INVALID_MESSAGE = (
        By.XPATH,
        "//p[contains(@class,'oxd-alert-content-text')]"
    )

class DashboardLocators:

    DASHBOARD_TEXT = (
        By.XPATH,
        "//h6[text()='Dashboard']"
    )

    PROFILE_ICON = (
        By.XPATH,
        "//span[@class='oxd-userdropdown-tab']"
    )

    LOGOUT = (
        By.XPATH,
        "//a[text()='Logout']"
    )

class AdminLocators:

    # Admin menu from left panel
    ADMIN_MENU = (
        By.XPATH,
        "//span[text()='Admin']"
    )

    # Username search textbox
    USERNAME = (
        By.XPATH,
        "(//input[@class='oxd-input oxd-input--active'])[2]"
    )

    # Search button
    SEARCH_BUTTON = (
        By.XPATH,
        "//button[@type='submit']"
    )

    # Username in search result
    RESULT_USERNAME = (
    By.XPATH,
    "(//div[@class='oxd-table-card']//div[@role='cell'])[2]"
    )

class AdminLocators:

    ADMIN_MENU = (
        By.XPATH,
        "//span[text()='Admin']"
    )

    ADMIN_HEADER = (
        By.XPATH,
        "//h6[text()='Admin']"
    )