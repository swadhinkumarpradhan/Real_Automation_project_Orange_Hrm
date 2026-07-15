import configparser
import os

class ReadConfig:

    config = configparser.ConfigParser()

    config.read(
        os.path.join(
            os.path.dirname(__file__),
            "..",
            "config",
            "config.ini"
        )
    )

    @staticmethod
    def get_url():
        return ReadConfig.config.get("COMMON", "url")

    @staticmethod
    def get_browser():
        return ReadConfig.config.get("COMMON", "browser")

    @staticmethod
    def get_username():
        return ReadConfig.config.get("COMMON", "username")

    @staticmethod
    def get_password():
        return ReadConfig.config.get("COMMON", "password")

    @staticmethod
    def implicit_wait():
        return int(ReadConfig.config.get("COMMON", "implicit_wait"))

    @staticmethod
    def explicit_wait():
        return int(ReadConfig.config.get("COMMON", "explicit_wait"))