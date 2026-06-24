import os.path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from google.oauth2 import service_account

SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]
SERVICE_ACCOUNT_FILE = "keys.json"

creds = service_account.Credentials.from_service_account_file(SERVICE_ACCOUNT_FILE, scopes=SCOPES)

SAMPLE_SPREADSHEET_ID = "13rn6a9fXT9c6GRuoTz521KkEd_X5sdQw0UZetwobt5Y"  # <--- REPLACE WITH YOUR ACTUAL ID
SAMPLE_RANGE_NAME = "sheet1!A:C"  # <---  Simplest possible range: single cell A1, sheet "mysheet"

service = build("sheets", "v4", credentials=creds)

sheet = service.spreadsheets()

result = sheet.values().get(spreadsheetId=SAMPLE_SPREADSHEET_ID, range=SAMPLE_RANGE_NAME).execute()
values = result.get("values", [])

print(values)
