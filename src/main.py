import logging

import yaml

from csv_writer import write_to_csv
from data_processor import process_data
from google_client import get_data_from_sheet


def main():
    """
    Main orchestrator for the Google Sheets parser.
    1. Loads configuration.
    2. Fetches data from the source sheet.
    3. Processes and transforms the data.
    4. Saves the result to a CSV file.
    """
    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s %(levelname)s: %(message)s"
    )
    logging.info("Parser started!")

    # 1. Load configuration
    logging.info("Loading configuration from 'config/settings.yaml'...")
    try:
        with open("config/settings.yaml", "r") as f:
            config = yaml.safe_load(f)
    except FileNotFoundError:
        logging.error("Configuration file 'config/settings.yaml' not found.")
        return

    sheet_urls = config.get("sheets", [])
    output_path = config.get("output_csv_path", "output/processed_candidates.csv")

    if not sheet_urls or sheet_urls[0] == "YOUR_SHEET_ID_OR_URL_HERE":
        logging.error(
            "Please update 'config/settings.yaml' with your Google Sheet URL(s)."
        )
        return

    # Define the exact columns and order for the destination file
    destination_columns = [
        "employee_id",
        "first_name",
        "middle_name",
        "last_name",
        "email",
        "personal_email",
        "date_of_birth",
        "gender",
        "hired_on",
        "phone_number",
        "mobile_number",
        "slack_username",
        "twitter_username",
        "linkedin_url",
        "facebook_url",
        "employment_type",
        "position",
        "department",
        "division",
        "location",
        "job_level",
        "skills",
        "reporting_to_employee_id",
        "access",
        "salary_amount",
        "salary_currency_code",
        "salary_frequency",
        "salary_effective_on",
        "probation ends on",
        "ldap_username",
        "Legal entity",
        "Job profile",
        "Substitutor",
        "LinkedIn URL",
    ]

    # Currently processes only the first sheet from the config list.
    # You can add a loop here to process multiple sheets if needed.
    target_sheet_url = sheet_urls[0]
    logging.info(f"Processing sheet: {target_sheet_url}")

    # 2. Fetch data from the sheet
    raw_data = get_data_from_sheet(target_sheet_url)

    if raw_data is not None and not raw_data.empty:
        # 3. Process the data
        processed_data = process_data(raw_data, destination_columns)

        logging.info(
            "Preview of processed data (first 5 rows):\n%s", processed_data.head()
        )

        # 4. Write the processed data to a CSV file
        write_to_csv(processed_data, output_path)
    elif raw_data is not None:
        logging.warning("The source sheet appears to be empty. No file was written.")
    else:
        logging.error("Failed to fetch data. Aborting.")


if __name__ == "__main__":
    main()
