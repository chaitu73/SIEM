import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


# 🔐 SMTP CONFIGURATION
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

SENDER_EMAIL = "raireddy530@gmail.com"
SENDER_PASSWORD = "ikfz jomz jrpk yjop"
RECEIVER_EMAIL = "devendrareddyvajrala@gmail.com"


def send_alert_email(subject, message):

    try:
        msg = MIMEMultipart()
        msg["From"] = SENDER_EMAIL
        msg["To"] = RECEIVER_EMAIL
        msg["Subject"] = subject

        msg.attach(MIMEText(message, "plain"))

        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.sendmail(SENDER_EMAIL, RECEIVER_EMAIL, msg.as_string())
        server.quit()

        print("✅ Alert email sent")

    except Exception as e:
        print("❌ Email error:", e)
