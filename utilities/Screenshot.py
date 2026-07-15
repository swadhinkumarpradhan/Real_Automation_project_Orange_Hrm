import os
from datetime import datetime


class Screenshot:

    @staticmethod
    def capture(driver, name):

        try:

            os.makedirs("screenshots", exist_ok=True)

            filename = datetime.now().strftime("%Y%m%d_%H%M%S")

            path = os.path.join(
                "screenshots",
                f"{name}_{filename}.png"
            )

            driver.save_screenshot(path)

            return path

        except Exception as e:
            print("Unable to capture screenshot:", e)