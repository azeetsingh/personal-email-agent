from email_reader import fetch_emails
from email_ai import analyze_email

# Fetch latest emails
emails = fetch_emails()

# Analyze emails
for email in emails:

    print("\n" + "=" * 60)

    result = analyze_email(
        email["sender"],
        email["subject"],
        email["body"]
    )

    print("SUBJECT:", email["subject"])
    print("\nAI ANALYSIS:")
    print(result)