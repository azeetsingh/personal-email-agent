import base64
from email.message import EmailMessage

from googleapiclient.errors import HttpError
from app.gmail_auth import connect_gmail


def create_email_draft(to, subject, body):

    service = connect_gmail()

    message = EmailMessage()

    message["To"] = to
    message["Subject"] = subject
    message.set_content(body)

    encoded_message = base64.urlsafe_b64encode(
        message.as_bytes()
    ).decode()

    draft = {
        "message": {
            "raw": encoded_message
        }
    }

    try:
        result = service.users().drafts().create(
            userId="me",
            body=draft
        ).execute()

        print("Draft created successfully!")
        print("Draft ID:", result["id"])

        return result

    except HttpError as error:
        print("Draft error:", error)


def send_email(to, subject, body):

    service = connect_gmail()

    message = EmailMessage()

    message["To"] = to
    message["Subject"] = subject
    message.set_content(body)

    encoded_message = base64.urlsafe_b64encode(
        message.as_bytes()
    ).decode()

    try:
        result = service.users().messages().send(
            userId="me",
            body={"raw": encoded_message}
        ).execute()

        print("Email sent successfully!")

        return result

    except HttpError as error:
        print("Sending error:", error)