# neParser

A universal tool for parsing data from Google Sheets and exporting it to CSV for further processing or import into other systems.

## Features
- Fetches data from any Google Sheet (URL configurable)
- Processes and aligns columns to your desired structure (set in code/config)
- Outputs a clean CSV file for further use
- No personal or sensitive data included by default

## Quick Start

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up Google API credentials:**
   - Create OAuth2 credentials in Google Cloud Console (or use a service account).
   - Download credentials.json and place it in `config/credentials.json` (do not commit to git).

3. **Configure settings:**
   - Edit `config/settings.yaml`:
     - Add your Google Sheet URL(s) to the `sheets` list.
     - Set the output CSV path if needed.

4. **Set your desired column structure:**
   - By default, the column structure is set in `src/main.py` as `destination_columns`.
   - You can edit this list to match your target format.

5. **Run the parser:**
   ```bash
   python src/main.py
   ```

6. **Result:**
   - The processed CSV will be saved to the path specified in `config/settings.yaml` (default: `output/candidates.csv`).

## Testing

Run unit tests:
```bash
python -m unittest discover tests
```

## Example config/settings.yaml
```yaml
sheets:
  - 'https://docs.google.com/spreadsheets/d/your_sheet_id/edit#gid=0'
output_csv_path: 'output/candidates.csv'
```

## Security & Privacy
- This repository contains no personal or sensitive data.
- All example files are templates only.
- Do not commit real credentials or private information.