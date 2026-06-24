import google.auth.exceptions
import google.generativeai as genai
import gspread
import json
from google.oauth2 import service_account
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')

class SheetsAI:
    def __init__(self, gemini_api_key, service_account_file, spreadsheet_id):
        """Initializes the SheetsAI class."""
        try:
            genai.configure(api_key=gemini_api_key)
            self.model = genai.GenerativeModel()
            self.spreadsheet_id = spreadsheet_id
            self.creds = service_account.Credentials.from_service_account_file(
                service_account_file, scopes=['https://www.googleapis.com/auth/spreadsheets'])
            self.client = gspread.authorize(self.creds)
            self.sheet = self.client.open_by_key(spreadsheet_id).sheet1
            logging.info("Successfully authenticated with Google Sheets API.")
        except FileNotFoundError:
            logging.error(f"Service account file not found: {service_account_file}")
            raise
        except ValueError:
            logging.error(f"Invalid service account file: {service_account_file}")
            raise
        except google.auth.exceptions.GoogleAuthError as e:
            logging.error(f"Google Auth Error: {e}")
            raise
        except gspread.exceptions.GSpreadException as e:
            logging.error(f"GSpread Error: {e}")
            raise
        except Exception as e:
            logging.error(f"Unexpected initialization error: {e}")
            raise

    def _validate_response(self, response_text):
        """Validates and cleans the Gemini response."""
        try:
            cleaned_response = response_text.replace("```json", "").replace("```", "").strip()
            instruction = json.loads(cleaned_response)
            logging.info(f"Successfully parsed instruction: {instruction}")
            return instruction
        except json.JSONDecodeError as e:
            logging.error(f"JSON parsing error: {e}\nResponse: {response_text}")
            return None
        except Exception as e:
            logging.error(f"Unexpected validation error: {e}")
            return None

    def _execute_operation(self, sheet, instruction):
        """Executes the spreadsheet operation."""
        if not instruction:
            return "Invalid instruction received."

        try:
            operation = instruction.get("operation")
            if operation == "updateCells":
                range_ = instruction.get("range")
                values = instruction.get("values")
                if not range_ or not values:
                    return "Missing 'range' or 'values' for updateCells."
                sheet.update(range_, values)
                return f"Updated cells in range: {range_}"

            elif operation == "appendRow":
                values = instruction.get("values")
                if not values:
                    return "Missing 'values' for appendRow."
                sheet.append_row(values)
                return "Appended row"

            elif operation == "createSheet":
                sheet_name = instruction.get("sheetName")
                if not sheet_name:
                    return "Missing 'sheetName' for createSheet."
                try:
                    # Attempt to create the sheet
                    self.client.open_by_key(self.spreadsheet_id).add_worksheet(title=sheet_name, rows=100, cols=26)
                    return f"Created sheet: {sheet_name}"
                except gspread.exceptions.APIError as e:
                    # Check if the error is due to the sheet already existing
                    if "A sheet with the name" in str(e) and "already exists" in str(e):
                        return f"Sheet '{sheet_name}' already exists."  # User-friendly message
                    else:
                        logging.error(f"Google Sheets API Error: {e}") # Other API errors
                        return f"Error: {e}"

            elif operation == "calculateFormula":
                formula = instruction.get("formula")
                output_range = instruction.get("range")
                if not formula or not output_range:
                    return "Missing 'formula' or 'range' for calculateFormula."
                sheet.update(output_range, [[formula]], raw=False)
                return f"Calculated formula and updated range: {output_range}"

            else:
                return f"Unsupported operation: {operation}"

        except gspread.exceptions.APIError as e:
            logging.error(f"Google Sheets API Error: {e}")
            return f"Error: {e}"
        except Exception as e:
            logging.error(f"Unexpected operation execution error: {e}")
            return f"Error: {e}"

    def execute_command(self, command):
        """Processes a natural language command and updates the spreadsheet."""
        prompt = f"""Convert this spreadsheet command to JSON format:
        Command: {command}
        Output format: {{"operation": "", "range": "", "values": [], "formula": ""}}
        Valid operations: updateCells, appendRow, createSheet, calculateFormula"""

        try:
            response = self.model.generate_content(prompt)
            instruction = self._validate_response(response.text)
            if instruction:
                result = self._execute_operation(self.sheet, instruction)
                return result
            else:
                return "Could not understand or execute the command."
        except Exception as e:
            logging.error(f"Gemini API Error: {e}")
            return f"Error: {e}"