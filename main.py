from pathlib import Path
import shutil

def organize_files(folder_path):
    folder = Path(folder_path)

    if not folder.exists():
        print("Folder tidak ditemukan ❌")
        return

    for file in folder.iterdir():
        if file.is_file():

            extension = file.suffix[1:].lower()

            if extension == "":
                extension = "others"

            target_folder = folder / extension
            target_folder.mkdir(exist_ok=True)

            new_file_path = target_folder / file.name

            # Kalau file dengan nama sama sudah ada
            counter = 1
            while new_file_path.exists():
                new_file_path = target_folder / f"{file.stem}_{counter}{file.suffix}"
                counter += 1

            shutil.move(str(file), str(new_file_path))

    print("Organize selesai tanpa overwrite 🔥")


if __name__ == "__main__":
    path = input("Masukkan path folder: ")
    organize_files(path)
