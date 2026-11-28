import os
import shutil
from pathlib import Path

# File extensions ki category mapping
EXTENSION_MAP = {
    # Documents
    ".pdf": "Documents",
    ".doc": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",
    ".xlsx": "Documents",
    ".xls": "Documents",
    ".csv": "Documents",
    ".pptx": "Documents",
    ".ppt": "Documents",

    # Images
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".gif": "Images",
    ".svg": "Images",
    ".webp": "Images",
    ".bmp": "Images",

    # Videos
    ".mp4": "Videos",
    ".mkv": "Videos",
    ".avi": "Videos",
    ".mov": "Videos",
    ".wmv": "Videos",
    ".flv": "Videos",

    # Archives
    ".zip": "Archives",
    ".rar": "Archives",
    ".7z": "Archives",
    ".tar": "Archives",
    ".gz": "Archives",

    # Code
    ".py": "Code",
    ".js": "Code",
    ".html": "Code",
    ".css": "Code",
    ".java": "Code",
    ".cpp": "Code",
    ".c": "Code",
    ".json": "Code",
    ".sql": "Code",
}

def get_unique_destination(dest_folder: Path, filename: str) -> Path:
    """Agar destination folder mein same naam ki file ho, toh _1, _2 lagakar unique naam banata hai."""
    dest_path = dest_folder / filename
    if not dest_path.exists():
        return dest_path

    stem = Path(filename).stem
    suffix = Path(filename).suffix
    counter = 1

    while True:
        new_name = f"{stem}_{counter}{suffix}"
        candidate = dest_folder / new_name
        if not candidate.exists():
            return candidate
        counter += 1

def organize_directory(target_dir: str):
    target_path = Path(target_dir).resolve()

    if not target_path.exists() or not target_path.is_dir():
        print(f"❌ Error: The directory '{target_dir}' does not exist.")
        return

    current_script = Path(__file__).resolve()
    moved_count = 0
    skipped_count = 0
    error_count = 0
    category_counts = {}

    print("\n========================================================")
    print(f"📂 Scanning Directory: {target_path}")
    print("========================================================")

    # os.scandir() se directory ki saari files inspect karna
    with os.scandir(target_path) as entries:
        for entry in entries:
            # Subfolders ko ignore karna, sirf files ko process karna
            if not entry.is_file():
                continue

            file_path = Path(entry.path).resolve()

            # Apni khud ki script file ko move hone se bachana
            if file_path == current_script:
                skipped_count += 1
                continue

            # Hidden files (jo '.' se shuru hoti hain) ko skip karna
            if entry.name.startswith("."):
                skipped_count += 1
                continue

            ext = file_path.suffix.lower()
            category = EXTENSION_MAP.get(ext, "Others")
            dest_folder = target_path / category

            try:
                # Category subfolder dynamically banana
                dest_folder.mkdir(exist_ok=True)

                # Naming collision check karke safe destination path lena
                dest_file_path = get_unique_destination(dest_folder, entry.name)

                # File ko safely move karna
                shutil.move(str(file_path), str(dest_file_path))

                moved_count += 1
                category_counts[category] = category_counts.get(category, 0) + 1
                print(f"✅ Moved: {entry.name}  -->  /{category}/{dest_file_path.name}")

            except PermissionError:
                error_count += 1
                print(f"⚠️ Permission Denied (File in use): {entry.name}")
            except FileExistsError:
                error_count += 1
                print(f"⚠️ File Already Exists: {entry.name}")
            except Exception as e:
                error_count += 1
                print(f"❌ Failed to move {entry.name}: {e}")

    # Formatted Execution Summary
    print("\n========================================================")
    print("                 EXECUTION SUMMARY                      ")
    print("========================================================")
    print(f"Total Files Relocated : {moved_count}")
    print(f"Total Files Skipped   : {skipped_count}")
    print(f"Errors / Locked Files : {error_count}")
    if category_counts:
        print("\nBreakdown by Category:")
        for cat, count in sorted(category_counts.items()):
            print(f"  • {cat:<12}: {count} file(s)")
    print("========================================================\n")

if __name__ == "__main__":
    print("========================================================")
    print("       AUTOMATED FILE ORGANIZER & CLEANUP UTILITY       ")
    print("========================================================")
    folder_input = input("Enter the full folder path to organize (or press Enter for current folder): ").strip()
    
    # Agar user quotes ("...") ke saath path paste kare toh unhe hatana
    folder_input = folder_input.strip('"').strip("'")
    
    if not folder_input:
        folder_input = os.getcwd()

    confirm = input(f"⚠️ Are you sure you want to organize files in:\n'{Path(folder_input).resolve()}'? (yes/no): ").strip().lower()
    if confirm in ("yes", "y"):
        organize_directory(folder_input)
    else:
        print("Operation cancelled.")


