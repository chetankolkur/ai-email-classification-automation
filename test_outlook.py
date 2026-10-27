
import os
import requests
from dotenv import load_dotenv

load_dotenv()

token = os.getenv("GRAPH_ACCESS_TOKEN")

if not token:
    print("ERROR: GRAPH_ACCESS_TOKEN is missing from .env")
    raise SystemExit(1)

url = "https://graph.microsoft.com/v1.0/me/messages"
headers = {
    "Authorization": f"Bearer {token}",
    "Accept": "application/json"
}
params = {
    "$top": 5,
    "$select": "subject,receivedDateTime,from"
}

print("Connecting to Outlook through Microsoft Graph...")

response = requests.get(
    url,
    headers=headers,
    params=params,
    timeout=20
)

print("HTTP Status:", response.status_code)

if response.status_code == 200:
    messages = response.json().get("value", [])
    print("Connection successful!")
    print("Emails retrieved:", len(messages))

    for email in messages:
        sender = email.get("from", {}).get(
            "emailAddress", {}
        ).get("address", "Unknown")

        print("\nSubject:", email.get("subject", "(No subject)"))
        print("From:", sender)
        print("Received:", email.get("receivedDateTime", "Unknown"))
else:
    print("Could not read emails.")
    print("Response:", response.text[:1000])
