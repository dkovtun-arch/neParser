import logging

import gspread
import pandas as pd
from google.auth import default
from gspread_dataframe import get_as_dataframe


def get_data_from_sheet(sheet_url: str) -> pd.DataFrame:
    """
    Authenticates with Google using Application Default Credentials (ADC),
    opens the specified Google Sheet by its URL, and fetches all data
    from the first visible worksheet.

    Args:
        sheet_url: The full URL of the Google Sheet.

    Returns:
        A pandas DataFrame containing the data from the sheet.
        Returns an empty DataFrame if an error occurs.
    """
    try:
        # Explicitly use Application Default Credentials
        logging.info(
            "Authenticating with Google using Application Default Credentials..."
        )
        creds, _ = default()
        gc = gspread.authorize(creds)
        logging.info("Authentication successful.")

        logging.info(f"Opening sheet by URL: {sheet_url}")
        spreadsheet = gc.open_by_url(sheet_url)

        # Get the first visible worksheet.
        worksheet = spreadsheet.get_worksheet(0)
        if not worksheet:
            logging.error("No worksheet found in the spreadsheet.")
            return pd.DataFrame()

        logging.info(f"Fetching data from worksheet: '{worksheet.title}'")

        # Use gspread-dataframe to get all data as a pandas DataFrame.
        # It automatically uses the first row as the header.
        df = get_as_dataframe(worksheet, evaluate_formulas=True)

        # The library sometimes returns a DataFrame with all NaN values if the sheet is empty
        df.dropna(how="all", inplace=True)

        logging.info("Data fetched successfully.")
        return df

    except gspread.exceptions.SpreadsheetNotFound:
        logging.error(f"Spreadsheet not found at URL: {sheet_url}")
        logging.error(
            "Please check the URL and make sure you have access to it with the account you used to log in."
        )
        return pd.DataFrame()
    except Exception as e:
        logging.error(f"An unexpected error occurred: {e}")
        return pd.DataFrame()
