# validator.py

import phonenumbers
from email_validator import validate_email, EmailNotValidError


def validate_email_field(email):

    if not email:
        return False

    try:
        validate_email(email)
        return True
    except EmailNotValidError:
        return False


def validate_phone_field(phone):

    if not phone:
        return False

    try:
        parsed = phonenumbers.parse(phone, None)
        return phonenumbers.is_valid_number(parsed)
    except:
        return False


def validate_number_field(value):

    if value is None:
        return False

    try:
        float(value)
        return True
    except:
        return False


def validate_field(field_name, value, field_config):

    if value is None:
        return False

    field_type = field_config.get("type")

    if field_type == "email":
        return validate_email_field(value)

    if field_type == "phone":
        return validate_phone_field(value)

    if field_type == "number":
        return validate_number_field(value)

    return True