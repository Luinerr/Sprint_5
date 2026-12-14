

import re

from faker import Faker


def generate_mail_invalid_mask():
    result = []
    faker = Faker()

    email_without_tld = f'{faker.user_name()}@{faker.domain_word()}'
    email_without_domain_name = f'{faker.user_name()}@{faker.tld()}'
    email_without_at = f'{faker.user_name()}{faker.domain_word()}{faker.tld()}'
    email_without_name = f'@{faker.domain_word()}{faker.tld()}'

    result.extend([
        [email_without_tld, faker.password()],
        [email_without_at, faker.password()],
        [email_without_domain_name, faker.password()],
        [email_without_name, faker.password()],
    ])

    return result

def keep_digits(text):
    return re.sub(r"\D+", "", text)
