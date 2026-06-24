from sheets_ai import SheetsAI  # Import your SheetsAI class

# Replace with your actual keys and file paths
GEMINI_API_KEY = "AIzaSyBTMexQW4idhwwn80T94PEUdqCS3E0yPJA"  # Get this from Google AI Studio
SERVICE_ACCOUNT_FILE = "credentials.json"  # Path to your downloaded JSON key
SPREADSHEET_ID = "1U4Pmhk4DmDDRDMJuPVAnxMmVS3VffD19JEe1beeFnTg"  # The ID from your Google Sheet URL

def main():
    try:
        print(f"Service account file path: {SERVICE_ACCOUNT_FILE}")
        # Create an instance of SheetsAI
        ai = SheetsAI(GEMINI_API_KEY, SERVICE_ACCOUNT_FILE, SPREADSHEET_ID)

        # Example commands
        commands = [
            "Put the formula =SUM(D2:D10) in cell D11", # Test Formula
            "Write Hello in A1 in summary sheet" # simple test
        ]

        for command in commands:
            result = ai.execute_command(command)
            print(f"Command: '{command}'\nResult: {result}\n")

    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    main()