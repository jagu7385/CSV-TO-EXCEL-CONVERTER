import pandas as pd
import argparse
import logging
import os
from datetime import datetime


# Setup Logging
logging.basicConfig(
    filename="converter.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# Clean Data Function
def clean_data(df, rename_dict):
    # Strip spaces from column names
    df.columns = df.columns.str.strip()

    if rename_dict:
        df.rename(columns=rename_dict, inplace=True)

    df.fillna("N/A", inplace=True)

    for col in df.columns:
        try:
           if df[col].astype(str).str.match(r"\d{4}-\d{2}-\d{2}").any():
            df[col] = pd.to_datetime(df[col], format="%Y-%m-%d", errors="coerce")
        except Exception:
            pass

    return df


# Main Converter Function
def convert_csv_to_excel(input_file, output_file, rename_dict):
    try:
        df = pd.read_csv(input_file)

        logging.info(f"Loaded CSV file: {input_file}")

        df = clean_data(df, rename_dict)

        df.to_excel(output_file, index=False)

        logging.info(f"Successfully converted to Excel: {output_file}")

        print(f"✔ Conversion complete! Saved to {output_file}")

    except FileNotFoundError:
        logging.error("CSV file not found.")
        print("❌ Error: Input CSV file not found.")

    except Exception as e:
        logging.error(f"Unexpected error: {str(e)}")
        print(f"❌ Error: {str(e)}")


# CLI Setup
def parse_arguments():
    parser = argparse.ArgumentParser(description="CSV to Excel Converter")

    parser.add_argument("--input", required=True, help="Path to input CSV file")
    parser.add_argument("--output", required=True, help="Path to output Excel file (.xlsx)")
    parser.add_argument("--rename", nargs='*', help="Rename columns (format: old:new)")

    return parser.parse_args()

# Process Rename Flag
def parse_rename_arguments(rename_args):
    rename_dict = {}
    if rename_args:
        for pair in rename_args:
            if ":" in pair:
                old, new = pair.split(":")
                rename_dict[old] = new
    return rename_dict


# Program Entry Point
if __name__ == "__main__":
    args = parse_arguments()
    rename_dict = parse_rename_arguments(args.rename)

    # Ensure output directory exists
    os.makedirs(os.path.dirname(args.output), exist_ok=True)

    convert_csv_to_excel(args.input, args.output, rename_dict)