from utilities.CsvUtils import CsvUtils

def test_csv():

    users = CsvUtils.read_csv(
        "testdata/users.csv"
    )

    for user in users:

        print(user)