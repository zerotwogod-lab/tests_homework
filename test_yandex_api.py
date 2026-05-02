import requests

TOKEN = "y0__wgBELvdjJYEGLeHQSCZl_ChFzyZ71Z0jJskLNCMxCR6zXn1BkiI"
BASE_URL = "https://cloud-api.yandex.net/v1/disk/resources"

headers = {"Authorization": f"OAuth {TOKEN}"}

def test_create_folder_success():
    folder = "test_folder"

    r = requests.put(BASE_URL, headers=headers, params={"path": folder})
    assert r.status_code in (201, 409)

    check = requests.get(BASE_URL, headers=headers, params={"path": folder})
    assert check.status_code == 200


def test_create_folder_no_token():
    r = requests.put(BASE_URL, params={"path": "folder"})
    assert r.status_code == 401


def test_create_folder_invalid_name():
    r = requests.put(BASE_URL, headers=headers, params={"path": "///bad///"})
    assert r.status_code in (400, 409)