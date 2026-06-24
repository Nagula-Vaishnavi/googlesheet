# Google Sheets AI

A Python application that uses Google's Gemini AI to process natural language commands and interact with Google Sheets.

## Features

- Natural language commands to control Google Sheets
- Support for operations like:
  - Updating cells
  - Appending rows
  - Creating new sheets
  - Calculating formulas
- Uses Google's Gemini AI for command interpretation
- Service account authentication for Google Sheets API

## Prerequisites

- Python 3.7+
- Google Cloud project with Google Sheets API enabled
- Gemini API key from [Google AI Studio](https://makersuite.google.com/app/apikey)
- Service account credentials (JSON file)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/Nagula-Vaishnavi/googlesheet.git
cd google sheets
```

2. Install required dependencies:
```bash
pip install gspread google-generativeai google-auth google-auth-oauthlib google-auth-httplib2 google-api-python-client
```

## Setup

1. **Get your Gemini API Key**
   - Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Create a new API key
   - Save it for later use

2. **Set up Google Cloud Service Account**
   - Go to [Google Cloud Console](https://console.cloud.google.com/)
   - Create a new project or select an existing one
   - Enable the Google Sheets API
   - Create a service account
   - Download the JSON key file
   - Rename it to `credentials.json` and place it in the `google sheets/` directory
   - Share your Google Sheet with the service account email

3. **Configure Environment Variables**
   - Set the following environment variables:
   ```powershell
   $env:GEMINI_API_KEY="your_gemini_api_key_here"
   $env:SPREADSHEET_ID="your_spreadsheet_id_here"
   ```

   Or create a `.env` file (optional):
   ```
   GEMINI_API_KEY=your_gemini_api_key_here
   SPREADSHEET_ID=your_spreadsheet_id_here
   ```

## Usage

Run the main script:
```bash
cd "google sheets"
python main.py
```

### Example Commands

The application processes natural language commands like:
- "Put the formula =SUM(D2:D10) in cell D11"
- "Write Hello in A1 in summary sheet"
- "Create a new sheet named Sales Data"
- "Append row with values: John, 25, Engineer"

## Project Structure

```
google sheets/
├── main.py              # Main entry point
├── sheets_ai.py         # SheetsAI class with Gemini integration
├── sheets.py            # Alternative Google Sheets API implementation
├── sheets2.py           # Additional utilities
├── credentials.json     # Service account credentials (not in git)
├── keys.json            # Additional keys (not in git)
└── tempCodeRunnerFile.py # Temporary file
```

## Security Notes

- Never commit `credentials.json` or `keys.json` to version control
- These files are already included in `.gitignore`
- Always use environment variables for sensitive data
- Rotate your API keys regularly

## Troubleshooting

**API Key Error**: If you see "Your API key was reported as leaked", create a new API key from Google AI Studio.

**Authentication Error**: Ensure your service account has access to the Google Sheet by sharing it with the service account email.

**Model Not Found**: The code uses the default Gemini model. If you encounter model errors, check the available models in the Google Generative AI documentation.

## License

This project is provided as-is for educational purposes.
