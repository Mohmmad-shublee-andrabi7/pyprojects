
import shutil
from pathlib import Path
from datetime import datetime

# ==========================================
#       SMART FILE ORGANIZER
# ==========================================

CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Audio": [".mp3", ".wav", ".aac", ".flac"],
    "Archives": [".zip", ".rar", ".7z", ".tar"],
    "Code": [".py", ".c", ".cpp", ".java", ".html", ".css", ".js"],
    "Applications": [".dmg", ".pkg", ".exe", ".app"]
}


def banner():
    print("=" * 55)
    print("             SMART FILE ORGANIZER")
    print("                  VERSION 1.0")
    print("=" * 55)


def get_category(extension):
    for category, extensions in CATEGORIES.items():
        if extension.lower() in extensions:
            return category

    return "Others"


def organize_files(folder_path):

    folder = Path(folder_path).expanduser()

    if not folder.exists() or not folder.is_dir():
        print("\nError: Directory does not exist.")
        return

    moved_count = 0

    for file in folder.iterdir():

        # Skip folders and the program itself
        if not file.is_file():
            continue

        if file.name == Path(__file__).name:
            continue

        category = get_category(file.suffix)

        destination_folder = folder / category
        destination_folder.mkdir(exist_ok=True)

        destination = destination_folder / file.name

        # Prevent overwriting existing files
        counter = 1

        while destination.exists():
            destination = destination_folder / (
                f"{file.stem}_{counter}{file.suffix}"
            )
            counter += 1

        try:
            shutil.move(str(file), str(destination))

            print(f"[MOVED] {file.name} -> {category}/")
            moved_count += 1

        except OSError as error:
            print(f"[ERROR] {file.name}: {error}")

    # Save activity log
    log_file = folder / "organizer.log"

    with open(log_file, "a") as log:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log.write(
            f"{timestamp} | {moved_count} files organized\n"
        )

    print("\n" + "=" * 55)
    print("ORGANIZATION COMPLETED")
    print(f"Total files moved: {moved_count}")
    print("=" * 55)


def show_categories():

    print("\nSUPPORTED FILE CATEGORIES")

    for category, extensions in CATEGORIES.items():
        print(f"\n{category}: {', '.join(extensions)}")

    print("\nOthers: All unsupported file types")


def main():

    while True:

        banner()

        print("\n[1] Organize Files")
        print("[2] Show Supported Categories")
        print("[3] Exit")

        choice = input("\nSelect an option: ")

        if choice == "1":

            folder = input(
                "\nEnter folder path to organize: "
            ).strip()

            confirm = input(
                "This will MOVE files. Continue? (yes/no): "
            )

            if confirm.lower() == "yes":
                organize_files(folder)
            else:
                print("Operation cancelled.")

        elif choice == "2":
            show_categories()

        elif choice == "3":
            print("\nShutting down Smart File Organizer...")
            break

        else:
            print("\nInvalid selection.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()

