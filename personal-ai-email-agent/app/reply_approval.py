from app.reply_generator import generate_reply 

def review_reply(sender, subject, body):

    draft = generate_reply(sender, subject, body)

    print("\nAI GENERATED REPLY:\n")
    print(draft)

    print("\n1. Approve")
    print("2. Edit")
    print("3. Reject")

    choice = input("\nSelect your choice: ")

    if choice == "1":
        print("\nReply approved. Ready for Gmail draft creation.")

    elif choice == "2":
        edited = input("\nEnter your edited reply:\n")
        print("\nEdited reply saved for review.")

    elif choice == "3":
        print("\nReply rejected.")

    else:
        print("\nInvalid choice.")


if __name__ == "__main__":

    review_reply(
        "hr@company.com",
        "Interview Invitation",
        "Your interview is scheduled for Monday at 10 AM. Please confirm."
    )