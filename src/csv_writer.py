import logging
import os

import pandas as pd


def write_to_csv(df: pd.DataFrame, file_path: str):
    """
    Saves the DataFrame to a CSV file.

    Args:
        df: The DataFrame to save.
        file_path: The path where the CSV file will be saved.
    """
    try:
        # Ensure the output directory exists
        output_dir = os.path.dirname(file_path)
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            logging.info(f"Created output directory: {output_dir}")

        logging.info(f"Saving data to '{file_path}'...")
        # Use index=False to avoid writing the DataFrame index as a column
        # Use encoding='utf-8-sig' to ensure compatibility with Excel
        df.to_csv(file_path, index=False, encoding="utf-8-sig")
        logging.info("Successfully saved the CSV file.")

    except Exception as e:
        logging.error(f"Error saving file: {e}")
