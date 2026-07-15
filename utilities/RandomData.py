from faker import Faker

fake = Faker()


class RandomData:

    @staticmethod
    def name():

        return fake.name()

    @staticmethod
    def email():

        return fake.email()

    @staticmethod
    def phone():

        return fake.phone_number()