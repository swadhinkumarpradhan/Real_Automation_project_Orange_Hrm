from utilities.APIUtils import APIUtils

def test_api():

    response = APIUtils.get(
        "https://jsonplaceholder.typicode.com/users/1"
    )

    print(response.status_code)
    print(response.json())

    assert response.status_code == 200