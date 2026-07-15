from utilities.JsonUtils import JsonUtils

data = JsonUtils.read_json(
    "testdata/users.json"
)

def test_json():

    for row in data:

        print(row["username"])

        print(row["password"])