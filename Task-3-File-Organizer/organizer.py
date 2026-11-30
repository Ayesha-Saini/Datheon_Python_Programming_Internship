
import os
import shutil
import argparse
from pathlib import Path
from datetime import datetime


# File extension to folder mapping
FILE_CATEGORIES = {
    ".pdf": "Documents",
    ".doc": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",
    ".xlsx": "Documents",
    ".xls": "Documents",
    ".ppt": "Documents",
    ".pptx": "Documents",
    ".csv": "Documents",

    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".gif": "Images",
    ".bmp": "Images",
    ".svg": "Images",
    ".webp": "Images",

    ".mp4": "Videos",
    ".mkv": "Videos",
    ".mov": "Videos",
    ".avi": "Videos",
    ".wmv": "Videos",

    ".zip": "Archives",
    ".rar": "Archives",
    ".7z": "Archives",
    ".tar": "Archives",
    ".gz": "Archives",

    ".py": "Code",
    ".java": "Code",
    ".c": "Code",
    ".cpp": "Code",
    ".js": "Code",
    ".html": "Code",
    ".css": "Code",
    ".json": "Code",
    ".sh": "Code"
}


def get_category(file_path):
    """Return the category for a file based on its extension."""
    extension = file_path.suffix.lower()
    return FILE_CATEGORIES.get(extension, "Others")


def get_unique_path(destination):
    """Generate a unique filename if a file already exists."""
    if not destination.exists():
        return destination

    parent = destination.parent
    stem = destination.stem
    suffix = destination.suffix
    counter = 1

    while True:
        new_path = parent / f"{stem}_{counter}{suffix}"

        if not new_path.exists():
            return new_path

        counter += 1


def organize_files(directory, dry_run=True):
    """Organize files into category folders."""
    directory = Path(directory).expanduser().resolve()

    if not directory.exists():
        print(f"Error: Directory does not exist: {directory}")
        return

    if not directory.is_dir():
        print(f"Error: The supplied path is not a directory: {directory}")
        return

    total_files = 0
    moved_files = 0
    skipped_files = 0
    failed_files = 0

    print("\n========== FILE ORGANIZER ==========")
    print(f"Directory: {directory}")
    print(f"Mode: {'DRY RUN - Preview only' if dry_run else 'LIVE - Moving files'}")
    print("------------------------------------")

    try:
        with os.scandir(directory) as entries:
            for entry in entries:

                if entry.is_symlink() or not entry.is_file(follow_symlinks=False):
                    continue

                total_files += 1
                source = Path(entry.path)

                try:
                    category = get_category(source)
                    category_folder = directory / category
                    destination = category_folder / source.name

                    # Skip files already in their correct category
                    if source.parent == category_folder:
                        skipped_files += 1
                        continue

                    destination = get_unique_path(destination)

                    if dry_run:
                        print(
                            f"[PREVIEW] {source.name} -> "
                            f"{category}/{destination.name}"
                        )
                        moved_files += 1
                        continue

                    category_folder.mkdir(exist_ok=True)

                    shutil.move(str(source), str(destination))

                    print(
                        f"[MOVED] {source.name} -> "
                        f"{category}/{destination.name}"
                    )
                    moved_files += 1

                except PermissionError:
                    print(f"[PERMISSION DENIED] {source.name}")
                    failed_files += 1

                except (OSError, shutil.Error) as error:
                    print(f"[ERROR] {source.name}: {error}")
                    failed_files += 1

    except PermissionError:
        print(f"Permission denied while accessing: {directory}")
        return

    except OSError as error:
        print(f"Unable to scan directory: {error}")
        return

    print("\n========== EXECUTION SUMMARY ==========")
    print(f"Total files scanned : {total_files}")
    print(f"Files {'previewed' if dry_run else 'moved'}       : {moved_files}")
    print(f"Files skipped       : {skipped_files}")
    print(f"Files failed        : {failed_files}")

    if dry_run:
        print("\nNo files were moved. Run again with --apply to organize them.")

    print("=======================================")


def main():
    parser = argparse.ArgumentParser(
        description="Automated File Organizer and Cleanup Utility"
    )

    parser.add_argument(
        "directory",
        nargs="?",
        default="~/Downloads",
        help="Directory to organize (default: ~/Downloads)"
    )

    parser.add_argument(
        "--apply",
        action="store_true",
        help="Actually move files. Without this flag, only preview."
    )

    args = parser.parse_args()

    organize_files(args.directory, dry_run=not args.apply)


if __name__ == "__main__":
    main()
