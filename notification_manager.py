import smtplib
import os
from dotenv import load_dotenv
load_dotenv()

class NotificationManager:
    def __init__(self):
        self.sender = os.environ["EMAIL"]
        self.password = os.environ["EMAIL_PASSWORD"]

    def send_email(self, to, medicine, current_price, target_price):
        subject = f"MedDeal Alert - {medicine} Price Drop!"
        body = f"""
    Hello!

    Good news! The price of {medicine} has dropped!

    Current Price : Rs.{current_price}
    Your Target   : Rs.{target_price}
    Check your nearby pharmacy now!

    - MedDeal Team
        """
        # ✅ Use email.mime for proper encoding
        from email.mime.text import MIMEText
        from email.mime.multipart import MIMEMultipart

        msg = MIMEMultipart()
        msg["From"] = self.sender
        msg["To"] = to
        msg["Subject"] = subject
        msg.attach(MIMEText(body, "plain", "utf-8"))  # ← utf-8 fixes the crash

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as connection:
            try:
                connection.login(self.sender, self.password)
                connection.send_message(msg)  # ← use send_message instead of sendmail
                print(f"✅ Email sent to {to}!")
            except Exception as e:
                print(f"❌ Email failed: {e}")