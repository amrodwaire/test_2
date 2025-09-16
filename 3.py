from faker import Faker
import csv
fake = Faker()
with open("users.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["username", "password"])
    for _ in range(10):
        writer.writerow([fake.user_name(), fake.password()])
        