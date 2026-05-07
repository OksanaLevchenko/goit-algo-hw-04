import argparse
import shutil
from pathlib import Path


def copy_files(source_dir: Path, dest_dir: Path):
    """
    Рекурсивно читаємо папку source_dir.
    Якщо знаходимо файл — копіюємо його в папку за розширенням.
    """
    try:
        for item in source_dir.iterdir():
            # Якщо папка призначення знаходиться всередині source_dir,
            # не заходимо в неї, щоб не копіювати файли нескінченно.
            if item.resolve() == dest_dir.resolve():
                continue

            if item.is_dir():
                copy_files(item, dest_dir)

            elif item.is_file():
                extension = item.suffix.lower().replace(".", "")

                if extension == "":
                    extension = "no_extension"

                new_folder = dest_dir / extension
                new_folder.mkdir(parents=True, exist_ok=True)

                new_file_path = new_folder / item.name
                shutil.copy2(item, new_file_path)

                print(f"Copied: {item} -> {new_file_path}")

    except PermissionError:
        print(f"No permission to read: {source_dir}")
    except FileNotFoundError:
        print(f"Folder not found: {source_dir}")
    except Exception as error:
        print(f"Error in {source_dir}: {error}")


def main():
    parser = argparse.ArgumentParser(description="Copy and sort files by extension")
    parser.add_argument("source", help="Path to source folder")
    parser.add_argument("destination", nargs="?", default="dist", help="Path to destination folder")

    args = parser.parse_args()

    source_dir = Path(args.source)
    dest_dir = Path(args.destination)

    if not source_dir.exists():
        print("Source folder does not exist.")
        return

    dest_dir.mkdir(parents=True, exist_ok=True)
    copy_files(source_dir, dest_dir)

    print("Done!")


if __name__ == "__main__":
    main()
