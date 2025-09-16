import smtplib
from email.mime.text import MIMEText
msg = MIMEText("hello")
msg["subject"] = "reminder"
msg["to"] = "friend@gmail.com"
msg["from"] = "you@gmail.com"
with smtplib.SMTP("smtp.gmail.com", 587) as server:
    server.starttls()
    server.login("you@gmail.com", "password")
    server.set_message(msg)