Option 1: Microsoft Graph API (recommended)
Prerequisite: Your app registration needs the Mail.Send application permission (not delegated) + admin consent.


curl -X POST \
  "https://login.microsoftonline.com/{TENANT_ID}/oauth2/v2.0/token" \
  -d "client_id={CLIENT_ID}" \
  -d "client_secret={CLIENT_SECRET}" \
  -d "scope=https://graph.microsoft.com/.default" \
  -d "grant_type=client_credentials"   

curl -X POST \
  "https://graph.microsoft.com/v1.0/users/{SENDER_EMAIL}/sendMail" \
  -H "Authorization: Bearer {ACCESS_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "message": {
      "subject": "Test Email",
      "body": {
        "contentType": "Text",
        "content": "Hello from my script!"
      },
      "toRecipients": [
        { "emailAddress": { "address": "recipient@example.com" } }
      ]
    },
    "saveToSentItems": false
  }'   


python version

import requests

TENANT_ID = "1b915b74-aee5-45a6-9d1f-cea54e1ff06f"
CLIENT_ID = "your-guid-here"
CLIENT_SECRET = "your-secret-here"
SENDER = "you@yourdomain.com"

# Get token
token_resp = requests.post(
    f"https://login.microsoftonline.com/{TENANT_ID}/oauth2/v2.0/token",
    data={
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
        "scope": "https://graph.microsoft.com/.default",
        "grant_type": "client_credentials"
    }
)
token = token_resp.json()["access_token"]

# Send email
resp = requests.post(
    f"https://graph.microsoft.com/v1.0/users/{SENDER}/sendMail",
    headers={"Authorization": f"Bearer {token}"},
    json={
        "message": {
            "subject": "Test Email",
            "body": {"contentType": "Text", "content": "Hello!"},
            "toRecipients": [{"emailAddress": {"address": "recipient@example.com"}}]
        },
        "saveToSentItems": False
    }
)
print(resp.status_code)  # 202 = success   


Option 2: SMTP with OAuth2 (XOAUTH2)
Prerequisite: Your app needs the SMTP.SendAsApp application permission + admin consent.

import smtplib
import base64
import requests

TENANT_ID = "1b915b74-aee5-45a6-9d1f-cea54e1ff06f"
CLIENT_ID = "your-guid-here"
CLIENT_SECRET = "your-secret-here"
SENDER = "you@yourdomain.com"

# Get token (note: different scope for SMTP)
token_resp = requests.post(
    f"https://login.microsoftonline.com/{TENANT_ID}/oauth2/v2.0/token",
    data={
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
        "scope": "https://outlook.office365.com/.default",
        "grant_type": "client_credentials"
    }
)
token = token_resp.json()["access_token"]

# Build XOAUTH2 auth string
auth_string = f"user={SENDER}\x01auth=Bearer {token}\x01\x01"
auth = base64.b64encode(auth_string.encode()).decode()

# Send via SMTP
server = smtplib.SMTP("smtp.office365.com", 587)
server.starttls()
server.login(SENDER, auth)
server.sendmail(SENDER, "recipient@example.com", "Subject: Test\n\nHello!")
server.quit()   


---
