from config.browser import Browser
from utilities.ReadConfig import ReadConfig

driver = Browser.get_driver(
    ReadConfig.get_browser()
)

driver.get(
    ReadConfig.get_url()
)

print(driver.title)

driver.quit()