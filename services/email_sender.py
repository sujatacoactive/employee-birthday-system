import os
from dotenv import load_dotenv
import smtplib

load_dotenv()

EMAIL = os.getenv("EMAIL")
APP_PASSWORD = os.getenv("APP_PASSWORD")

def send_birthday_email(person, email):
    s = smtplib.SMTP('smtp.gmail.com', 587)
    s.starttls()
    s.login(EMAIL, APP_PASSWORD)

    message = f"Happy Birthday {person}"

    s.sendmail(EMAIL, email, message)

    s.quit()

    print("Email sent")
