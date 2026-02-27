from datetime import date
from services.db import get_connection
from services.email_sender import send_birthday_email

def check_birthdays():
    today = date.today()

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT name, email, date_of_birth FROM employee_data"
    )

    employee_data = cursor.fetchall()

    cursor.close()
    conn.close()

    emails = []
    birthday_people = []

    for name, email, date_of_birth in employee_data:
        #all_emails.append(email)

        if date_of_birth.month == today.month and date_of_birth.day == today.day:
            birthday_people.append(name)
            emails.append(email)

    for person, email in zip(birthday_people, emails):
        send_birthday_email(person, email)

    print("Birthday check completed")


