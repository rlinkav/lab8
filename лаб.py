import re
email_pattern = re.compile(
    r"^(?:[a-zA-Z0-9!#$%&'*+/=?^_`{|}~-]+(?:\.[a-zA-Z0-9!#$%&'*+/=?^_`{|}~-]+)*"
    r'|"(?:[\x01-\x08\x0b\x0c\x0e-\x1f\x21\x23-\x5b\x5d-\x7f]|\\[\x00-\x7f])*")@'
    r"(?:(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+"
    r"[a-zA-Z]{2,63}|"
    r"\[(?:(?:25[0-5]|2[0-4][0-9]|1?[0-9]{1,2})(?:\.(?:25[0-5]|2[0-4][0-9]|1?[0-9]{1,2})){3}|IPv6:[a-fA-F0-9:.]+)\])$"
)
def is_valid_email(email: str) -> bool:
    return bool(email_pattern.match(email))
tests = [
    "mail@mail.ru",
    "valid@megapochta.com",
    "bug@@@com.ru",
    "@val.ru",
    "Just Text2"
]
for email in tests:
    print(f"{email} -> {is_valid_email(email)}")