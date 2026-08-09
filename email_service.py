def is_valid_email(email):
    if "@" in email:
        return True

    return False


def create_email_message(sender, receiver, subject, body):
    return {
        "from": sender,
        "to": receiver,
        "subject": subject,
        "body": body
    }