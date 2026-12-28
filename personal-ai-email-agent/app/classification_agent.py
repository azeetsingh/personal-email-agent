from email_reader import fetch_emails
from email_classifier import classify_email


emails = fetch_emails()

for email in emails:

    result = classify_email(
        email["sender"],
        email["subject"],
        email["body"]
    )

    print("\n----------------------------")
    print("SUBJECT:", email["subject"])
    print("CATEGORY:", result["category"])
    print("PRIORITY:", result["priority"])
    print("REPLY REQUIRED:", result["reply_required"])
    print("REASON:", result["reason"])