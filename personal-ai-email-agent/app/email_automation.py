from app.email_sender import create_email_draft, send_email


def email_approval():

    recipient = input("Enter recipient email: ")

    subject = input("Enter email subject: ")

    body = input("Enter email body: ")

    print("\n1. Create Gmail Draft")
    print("2. Send Email")
    print("3. Cancel")

    choice = input("\nSelect option: ")

    if choice == "1":

        create_email_draft(
            recipient,
            subject,
            body
        )

    elif choice == "2":

        print("\nEMAIL PREVIEW")
        print("To:", recipient)
        print("Subject:", subject)
        print("Body:", body)

        confirm = input("\nType YES to send: ")

        if confirm == "YES":

            send_email(
                recipient,
                subject,
                body
            )

        else:
            print("Sending cancelled.")

    else:
        print("Operation cancelled.")


if __name__ == "__main__":
    email_approval()