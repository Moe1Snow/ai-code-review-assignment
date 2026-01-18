def count_valid_emails(emails):
    count = 0

    for email in emails:
        if isinstance(email, str) and "@" in email:
            local,_,domain = email.partition("@")
            if local and domain:
                count += 1

    return count
