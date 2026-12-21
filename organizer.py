import os
import shutil
import logging
from pathlib import Path

BASE_DIR = Path(__file__).parent
TARGET_FOLDER = Path.home() / "Downloads"
LOG_FILE = BASE_DIR / "organizer.log"

EXTENSION_MAP = {
    ".pdf": "Documents",
    ".doc": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",
    ".csv": "Documents",
    ".xlsx": "Documents",
    ".pptx": "Documents",

    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".gif": "Images",
    ".webp": "Images",

    ".mp4": "Videos",
    ".mkv": "Videos",
    ".avi": "Videos",
    ".mov": "Videos",

    ".zip": "Archives",
    ".rar": "Archives",
    ".7z": "Archives",

    ".py": "Code",
    ".html": "Code",
    ".css": "Code",
    ".js": "Code",
    ".java": "Code",
    ".c": "Code",
    ".cpp": "Code"
}

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def get_unique_destination(folder, filename):
    destination = folder / filename
    file_stem = Path(filename).stem
    file_suffix = Path(filename).suffix
    number = 1

    while destination.exists():
        destination = folder / f"{file_stem} ({number}){file_suffix}"
        number += 1

    return destination


def organize_files():
    if not TARGET_FOLDER.exists():
        print(f"Folder not found: {TARGET_FOLDER}")
        return

    total_files = 0
    moved_files = 0
    skipped_files = 0

    for item in os.scandir(TARGET_FOLDER):
        if not item.is_file():
            continue

        total_files += 1
        source_file = Path(item.path)
        category = EXTENSION_MAP.get(source_file.suffix.lower(), "Others")
        destination_folder = TARGET_FOLDER / category
        destination_folder.mkdir(exist_ok=True)

        destination_file = get_unique_destination(
            destination_folder,
            source_file.name
        )

        try:
            shutil.move(str(source_file), str(destination_file))
            moved_files += 1
            logging.info("Moved %s to %s", source_file.name, category)
            print(f"Moved: {source_file.name} -> {category}")

        except (PermissionError, FileExistsError) as error:
            skipped_files += 1
            logging.error("Could not move %s: %s", source_file.name, error)
            print(f"Skipped: {source_file.name} ({error})")

        except OSError as error:
            skipped_files += 1
            logging.error("System error for %s: %s", source_file.name, error)
            print(f"Skipped: {source_file.name} ({error})")

    print("\n--- Execution Summary ---")
    print(f"Total files scanned: {total_files}")
    print(f"Files moved: {moved_files}")
    print(f"Files skipped: {skipped_files}")
    print(f"Log file created: {LOG_FILE.name}")


if __name__ == "__main__":
    organize_files()