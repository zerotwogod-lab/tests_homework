import pytest
from tasks import check_age, triangle_type, check_email

@pytest.mark.parametrize("age, expected", [
    (10, "Доступ запрещён"),
    (18, "Доступ разрешён"),
])
def test_check_age(age, expected):
    assert check_age(age) == expected


@pytest.mark.parametrize("a, b, c, expected", [
    (3, 3, 3, "равносторонний"),
    (5, 5, 3, "равнобедренный"),
    (2, 3, 4, "разносторонний"),
])
def test_triangle_type(a, b, c, expected):
    assert triangle_type(a, b, c) == expected


@pytest.mark.parametrize("email, expected", [
    ("test@mail.com", True),
    ("invalid", False),
])
def test_check_email(email, expected):
    assert check_email(email) == expected