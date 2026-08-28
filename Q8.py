emails = [
    "ali@gmail.com", "sara@yahoo.com", "ali@gmail.com", 
    "ahmed@gmail.com", "sara@yahoo.com", "zain@hotmail.com"
]

unique_emails = []

for email in emails:
    if email not in unique_emails:
        unique_emails.append(email)

print("Original list:", emails)
print("Cleaned list:", unique_emails)