import os
from dotenv import load_dotenv
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage
from email.mime.base import MIMEBase
from email.utils import make_msgid
from email import encoders
from services.birthday_GIF import create_birthday_gif


load_dotenv()

EMAIL = os.getenv("EMAIL")
APP_PASSWORD = os.getenv("APP_PASSWORD")

def send_birthday_email(person, email):

    fromaddr = EMAIL
    toaddr = email

    #message = f"Happy Birthday {person}"
    create_birthday_gif(person.split()[0])

    msg = MIMEMultipart()

    msg['From'] = fromaddr
    msg['To'] = toaddr
    msg['Subject'] = "Wishing Happy Birthday"

    body = f"Happy Birthday {person}"
    msg.attach(MIMEText(body, "plain"))

    image_cid = make_msgid(domain='example.com')[1:-1] # Unique Content-ID
    html_body = f"""
        <html>
            <body>
                <p>GIF:</p>
                <img src="cid:{image_cid}">
            </body>
        </html>
        """
    msg.attach(MIMEText(html_body, 'html'))

    with open(r'C:\Users\sujat\Desktop\Calendar\employee-birthday-system\birthday.gif', 'rb') as f:
        image = MIMEImage(f.read())
    image.add_header('Content-ID', f'<{image_cid}>') # Match CID
    msg.attach(image)

    # Converts the Multipart msg into a string
    text = msg.as_string()

    s = smtplib.SMTP('smtp.gmail.com', 587)
    s.starttls()
    s.login(EMAIL, APP_PASSWORD)

    s.sendmail(fromaddr, toaddr, text)
    s.quit()

    print("Email sent")
