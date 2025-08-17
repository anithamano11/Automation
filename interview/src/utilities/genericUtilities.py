import random
import logging as logger
import string

def generate_random_email_and_password(domain=None, email_prefix=None):
    logger.debug("Generating random email and password")
    if not domain:
        domain = 'supersqa.com'
    if not email_prefix:
        email_prefix = 'testuser'

    # Generate random string for email
    random_email_string_length = 10
    email_random_part = "".join(random.choices(string.ascii_lowercase + string.digits, k=random_email_string_length))
    email = f"{email_prefix}_{email_random_part}@{domain}"

    # Generate random string for password
    password_length = 20
    password_chars = string.ascii_letters + string.digits + string.punctuation
    password = "".join(random.choices(password_chars, k=password_length))

    random_info = {'email': email, 'password': password}
    logger.debug(f"Randomly generated email and password: {random_info}")
    return random_info

# Example usage:
if __name__ == "__main__":
    print(generate_random_email_and_password())
