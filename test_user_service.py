from user_service import UserService


def test_add_user():
    service = UserService()

    user = service.add_user(
        "Bisma",
        "bisma@example.com"
    )

    assert user["username"] == "Bisma"
    assert user["email"] == "bisma@example.com"


def test_find_user():
    service = UserService()

    service.add_user(
        "Bisma",
        "bisma@example.com"
    )

    user = service.find_user("Bisma")

    assert user is not None
    assert user["email"] == "bisma@example.com"


def test_delete_user():
    service = UserService()

    service.add_user(
        "Bisma",
        "bisma@example.com"
    )

    assert service.delete_user("Bisma") is True
    assert service.find_user("Bisma") is None