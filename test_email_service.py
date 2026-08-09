from email_service import is_valid_email, create_email_message


def test_valid_email():
    assert is_valid_email("bisma@example.com") is True


def test_invalid_email():
    assert is_valid_email("bismaexample.com") is False


def test_create_email():
    message = create_email_message(
        "a@example.com",
        "b@example.com",
        "Hello",
        "Test message"
    )

    assert message["from"] == "a@example.com"
    assert message["to"] == "b@example.com"
    assert message["subject"] == "Hello"