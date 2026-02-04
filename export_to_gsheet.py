import gspread
import pandas as pd
from google.auth import default
from gspread_dataframe import set_with_dataframe

# Path to local CSV file (update as needed)
csv_path = "output/candidates.csv"

# Google Sheets URL (replace with your sheet URL)
sheet_url = "https://docs.google.com/spreadsheets/d/YOUR_SHEET_ID/edit"


def main():
    print("Loading data from CSV...")
    df = pd.read_csv(csv_path)

    print("Authenticating with Google...")
    creds, _ = default()
    gc = gspread.authorize(creds)

    print("Opening Google Sheet...")
    spreadsheet = gc.open_by_url(sheet_url)
    worksheet = spreadsheet.get_worksheet(0)  # First worksheet

    print("Exporting data to Google Sheets...")
    set_with_dataframe(worksheet, df)
    print("Done! Data exported to Google Sheets.")


if __name__ == "__main__":
    main()
