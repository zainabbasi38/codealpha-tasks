import re

with open("employees_data.txt", "r") as file:
    text = file.read()

emails = re.findall(r"[a-zA-Z0-9._%+-]+@gmail.com", text)

with open("extracted_emails.txt", "w") as output:
    for email in emails:
        output.write(email + "\n")

print("Emails extracted successfully!")
