import streamlit as st

from email_reader import fetch_emails
from email_classifier import classify_email
from app.reply_generator import generate_reply
from email_sender import create_email_draft, send_email


st.set_page_config(
    page_title="Personal AI Email Agent",
    page_icon="📧",
    layout="wide"
)

st.title("📧 Personal AI Email Agent")
st.caption("Your intelligent personal email assistant")

# Sidebar
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Section",
    ["Dashboard", "Inbox", "AI Assistant"]
)

# Dashboard
if page == "Dashboard":

    st.header("Dashboard")

    st.info("Welcome to your Personal AI Email Agent!")

    if st.button("Fetch Latest Emails"):
        st.session_state.emails = fetch_emails()

    emails = st.session_state.get("emails", [])

    st.metric("Emails Loaded", len(emails))

    st.write("Your AI email assistant is ready.")

# Inbox
elif page == "Inbox":

    st.header("Your Inbox")

    if "emails" not in st.session_state:
        st.session_state.emails = []

    if st.button("Refresh Inbox"):
        st.session_state.emails = fetch_emails()

    for index, email in enumerate(
        st.session_state.emails
    ):

        with st.expander(email["subject"]):

            st.write("Sender:", email["sender"])
            st.write("Email:", email["body"][:1500])

            if st.button(
                "Classify Email",
                key=f"classify_{index}"
            ):

                result = classify_email(
                    email["sender"],
                    email["subject"],
                    email["body"]
                )

                st.json(result)

# AI Assistant
elif page == "AI Assistant":

    st.header("AI Reply Assistant")

    sender = st.text_input("Recipient Email")

    subject = st.text_input("Email Subject")

    body = st.text_area("Email Content")

    if st.button("Generate AI Reply"):

        if sender and subject and body:

            reply = generate_reply(
                sender,
                subject,
                body
            )

            st.session_state.reply = reply

        else:
            st.warning("Please complete all fields.")

    if "reply" in st.session_state:

        st.subheader("Generated Reply")

        edited_reply = st.text_area(
            "Review and edit your reply",
            value=st.session_state.reply,
            height=200
        )

        if st.button("Create Gmail Draft"):

            create_email_draft(
                sender,
                "Re: " + subject,
                edited_reply
            )

            st.success("Gmail draft created!")

        if st.button("Send Approved Email"):

            confirm = st.checkbox(
                "I have reviewed and approved this email."
            )

            if confirm:

                send_email(
                    sender,
                    "Re: " + subject,
                    edited_reply
                )

                st.success("Email sent successfully!")
            else:
                st.warning("Approval required.")