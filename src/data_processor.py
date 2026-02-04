import logging

import pandas as pd


def process_data(df: pd.DataFrame, destination_columns: list) -> pd.DataFrame:
    """
    Aligns the DataFrame to the destination columns structure.
    Adds any missing columns required by the destination format.
    Ensures the final column order matches the destination.

    Args:
        df: The raw DataFrame fetched from the source Google Sheet.
        destination_columns: A list of column names for the final CSV.

    Returns:
        A transformed DataFrame ready to be saved.
    """
    logging.info("Processing data...")

    # Add missing destination columns and fill with empty values
    logging.info("Aligning with destination columns...")
    final_df = pd.DataFrame()

    for col in destination_columns:
        if col in df.columns:
            final_df[col] = df[col]
        else:
            final_df[col] = None

    # 4. Re-order columns to exactly match the destination format if provided
    final_columns_order = [
        col for col in destination_columns if col in final_df.columns
    ]
    for col in final_df.columns:
        if col not in final_columns_order:
            final_columns_order.append(col)

    final_df = final_df[final_columns_order]

    logging.info("Data processing complete.")
    return final_df
