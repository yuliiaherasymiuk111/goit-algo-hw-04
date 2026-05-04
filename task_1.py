import shutil
from pathlib import Path
import sys


def copy_files(source_dir, dest_dir):
    try:
        for item in source_dir.iterdir():

            if item.is_dir():
                copy_files(item, dest_dir)  # рекурсія

            else:
                extension = item.suffix[1:]  # без крапки
                if extension == "":
                    extension = "no_extension"

                target_folder = dest_dir / extension
                target_folder.mkdir(parents=True, exist_ok=True)

                shutil.copy(item, target_folder / item.name)

    except Exception as e:
        print(f"Помилка: {e}")


def main():
    if len(sys.argv) < 2:
        print("Вкажи шлях до папки!")
        return

    source = Path(sys.argv[1])

    if not source.exists():
        print("Такої папки не існує!")
        return

    destination = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("dist")

    destination.mkdir(parents=True, exist_ok=True)

    copy_files(source, destination)

    print("Готово! Файли відсортовано.")


if __name__ == "__main__":
    main()