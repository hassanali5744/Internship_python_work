
import os
import re
import csv
import shutil
from pathlib import Path

# Configuration Constants
TARGET_DIR = Path("./workspace_data")
LOG_DIR_NAME = "logs"
TXT_DIR_NAME = "text"
UNKNOWN_DIR_NAME = "misc"
MASTER_CSV_PATH = TARGET_DIR / "master_extracted_records.csv"

# Regular Expression Compilations
EMAIL_REGEX = re.compile(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}')
TXN_ID_REGEX = re.compile(r'\bTXN-[A-Z0-9]{8,12}\b')


def setup_mock_environment():
    """Initializes a local dirty mock workspace folder layout for target script execution."""
    TARGET_DIR.mkdir(exist_ok=True)
    
    # Generate mock log contents
    log_content_1 = "System Alert at 10:00 AM. Admin contact: admin@company.com. Process TXN-A1B2C3D4 completed successfully."
    log_content_2 = "Error resolved by engineer.support@tech.org. Refund issued under transaction hash TXN-99887766XX."
    
    (TARGET_DIR / "system_log.logs").write_text(log_content_1)
    (TARGET_DIR / "transaction_history.txt").write_text(log_content_2)
    (TARGET_DIR / "readme.md").write_text("# Readme document containing no vital matches.")
    print(f"[Setup] Mock environment generated at path: {TARGET_DIR.resolve()}\n")


def organize_and_parse_directory():
    """Parses unorganized target folder, categorizes extensions, extracts regex strings, and populates a master CSV."""
    if not TARGET_DIR.exists():
        print(f"Error: Target directory '{TARGET_DIR}' does not exist.")
        return

    extracted_records = []

    print("--- Phase 1: Organizing Unstructured Files ---")
    # Traverse directory items
    for item in list(TARGET_DIR.iterdir()):
        # Avoid treating existing directories or the output CSV as raw processing targets
        if item.is_dir() or item == MASTER_CSV_PATH:
            continue
            
        file_extension = item.suffix.lower().replace('.', '')
        
        # Route sub-directory assignment based on rules
        if file_extension in ['logs', 'log']:
            sub_folder = TARGET_DIR / LOG_DIR_NAME
        elif file_extension in ['txt', 'md']:
            sub_folder = TARGET_DIR / TXT_DIR_NAME
        else:
            sub_folder = TARGET_DIR / UNKNOWN_DIR_NAME
            
        sub_folder.mkdir(exist_ok=True)
        destination_path = sub_folder / item.name
        
        # Move files securely using shutil
        shutil.move(str(item), str(destination_path))
        print(f"Moved: '{item.name}' -> '{sub_folder.name}/'")

        # --- Phase 2: Text Extraction Pass ---
        if file_extension in ['logs', 'log', 'txt']:
            try:
                content = destination_path.read_text()
                
                # Search targets using the pre-compiled regex objects
                emails = EMAIL_REGEX.findall(content)
                transactions = TXN_ID_REGEX.findall(content)
                
                # Pair and append data entries
                for email in emails:
                    extracted_records.append({"Source File": destination_path.name, "Data Type": "Email Address", "Extracted Value": email})
                for txn in transactions:
                    extracted_records.append({"Source File": destination_path.name, "Data Type": "Transaction ID", "Extracted Value": txn})
            except Exception as e:
                print(f"Failed parsing text within file {destination_path.name}: {e}")

    # --- Phase 3: Writing Master Data Artifact ---
    if extracted_records:
        print("\n--- Phase 3: Exporting Extracted Data To Master CSV ---")
        csv_headers = ["Source File", "Data Type", "Extracted Value"]
        
        try:
            with open(MASTER_CSV_PATH, mode='w', newline='', encoding='utf-8') as csv_file:
                writer = csv.DictWriter(csv_file, fieldnames=csv_headers)
                writer.writeheader()
                writer.writerows(extracted_records)
            print(f"Success! Master logs exported cleanly to: {MASTER_CSV_PATH.name}\n")
        except IOError as e:
            print(f"File System Write Failure on generating CSV: {e}")
    else:
        print("\nNo matching tracking records patterns discovered.")


if __name__ == "__main__":
    setup_mock_environment()
    
    organize_and_parse_directory()