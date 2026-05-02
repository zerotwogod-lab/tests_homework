def check_age(age):
    if age < 18:
        return "Доступ запрещён"
    return "Доступ разрешён"


def triangle_type(a, b, c):
    if a == b == c:
        return "равносторонний"
    elif a == b or b == c or a == c:
        return "равнобедренный"
    else:
        return "разносторонний"


def check_email(email):
    return "@" in email and "." in email