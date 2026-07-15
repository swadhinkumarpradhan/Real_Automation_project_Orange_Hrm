import requests


class APIUtils:

    @staticmethod
    def get(url):

        return requests.get(url)

    @staticmethod
    def post(url, body):

        return requests.post(

            url,

            json=body
        )