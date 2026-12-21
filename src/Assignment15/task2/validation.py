"""Validate email addresses, phone numbers, URLs, and IPv4 addresses."""

import re


def validate_email(email: str) -> str:
    """Validate an email address.

    Args:
        email (str): Email to validate.

    Returns:
        str: The validation output.
    """
    pattern = r"[a-zA-Z0-9._-]+@[a-zA-Z0-9-]+\.[a-z]{2,6}"

    return "Valid" if re.fullmatch(pattern, email) else "Invalid"


def validate_phone(phone: str) -> str:
    """Validate a US phone number in xxx-xxx-xxxx format.

    Args:
        phone (str):Phone number to validate.

    Returns:
        str: The validation output.
    """
    pattern = r"[0-9]{3}-[0-9]{3}-[0-9]{4}"

    return "Valid" if re.fullmatch(pattern, phone) else "Invalid"


def validate_url(url: str) -> str:
    """Validate an HTTP or HTTPS URL.

    Args:
        url (str): The url to validate.

    Returns:
        str: The validation output.
    """
    pattern = r"https?://[a-zA-Z0-9-]+\.[a-z]{2,6}"

    return "Valid" if re.fullmatch(pattern, url) else "Invalid"


def validate_ip(ip: str) -> str:
    """Validates IPv4 address.

    Args:
        ip (str): The ip address to validates.

    Returns:
        str: The validation output.
    """
    octet = r"(?:25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])"
    pattern = rf"{octet}\.{octet}\.{octet}\.{octet}"

    return "Valid" if re.fullmatch(pattern, ip) else "Invalid"


if __name__ == "__main__":
    print(validate_email("rdharun@gmail.com"))
    print(validate_phone("123-456-1234"))
    print(validate_ip("127.0.0.1"))
    print(validate_url("https://www.geeksforgeeks.org"))
