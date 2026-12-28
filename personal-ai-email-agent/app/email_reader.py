import base64
from googleapiclient.errors import HttpError

from gmail_auth import connect_gmail


def get_email_body(payload):

    body = ""

    if "parts" in payload:
        for part in payload["parts"]:
            body += get_email_body(part)

    elif payload.get("mimeType") == "text/plain":
        data = payload.get("body", {}).get("data")

        if data:
            body = base64.urlsafe_b64decode(data).decode(
                "utf-8", errors="replace"
            )

    return body


def fetch_emails():

    service = connect_gmail()
    email_list = []

    try:
        results = service.users().messages().list(
            userId="me",
            maxResults=10
        ).execute()

        messages = results.get("messages", [])

        for message in messages:

            email = service.users().messages().get(
                userId="me",
                id=message["id"],
                format="full"
            ).execute()

            headers = email["payload"].get("headers", [])

            sender = next(
                (h["value"] for h in headers if h["name"] == "From"),
                "Unknown"
            )

            subject = next(
                (h["value"] for h in headers if h["name"] == "Subject"),
                "No Subject"
            )

            date = next(
                (h["value"] for h in headers if h["name"] == "Date"),
                "Unknown"
            )

            body = get_email_body(email["payload"])

            email_list.append({
                "sender": sender,
                "subject": subject,
                "body": body
            })

    except HttpError as error:
        print("Gmail API Error:", error)

    return email_list


if __name__ == "__main__":
    fetch_emails()