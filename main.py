import os
import shutil
import re
import requests


source_folder = "source_images"
destination_folder = "jpg_images"

os.makedirs(destination_folder, exist_ok=True)

for file in os.listdir(source_folder):
    if file.lower().endswith(".jpg"):
        shutil.move(
            os.path.join(source_folder, file),
            os.path.join(destination_folder, file)
        )

print("jpg moved successfully")

input_txt = "input.txt"
output_txt = "emails.txt"

email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

with open(input_txt, "r") as file:
    content = file.read()

emails = re.findall(email_pattern, content)

with open(output_txt, "w") as file:
    for email in emails:
        file.write(email + "\n")

print("emails extracted from input.txt")

url = "https://new3.hdhub4u.fo/?utm=mn"
response = requests.get(url)

title_match = re.search(r"<title>(.*?)</title>", response.text, re.IGNORECASE)

if title_match:
    with open("webpage_title.txt", "w") as file:
        file.write(title_match.group(1))

print("searched for webpage title from the url")
