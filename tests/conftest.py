import pytest

from utilities.DriverFactory import DriverFactory
from utilities.ReadConfig import ReadConfig
from utilities.Screenshot import Screenshot


# Add command line option
def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default=None,
        help="Browser Name"
    )


@pytest.fixture()
def setup(request):

    # Read browser from command line
    browser = request.config.getoption("--browser")

    # If no browser is passed, read from config.ini
    if browser is None:
        browser = ReadConfig.get_browser()

    driver = DriverFactory.get_driver(browser)

    driver.get(ReadConfig.get_url())

    yield driver

    DriverFactory.quit_driver()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield

    report = outcome.get_result()

    if report.when == "call" and report.failed:

        driver = item.funcargs.get("setup")

        if driver:
            try:
                Screenshot.capture(driver, item.name)
            except Exception as e:
                print("Screenshot Error:", e)