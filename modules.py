import hashlib
import json
import os

DATABASE = "hashes.json"
def ctrlhash(path):
    if not os.path.isfile(path):
        raise FileNotFoundError(f"Не найден файл: {path}")

    sha256 = hashlib.sha256()
    with open(path, "rb") as file:
        while True:
            chunk = file.read(4096)
            if not chunk:
                break
            sha256.update(chunk)

    return sha256.hexdigest()


def load():
    if not os.path.exists(DATABASE):
        return {}

    try:
        with open(DATABASE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            print("Неверный формат БД, попробуйте создать пустую базу данных.")
            return {}

        return data

    except (json.JSONDecodeError, OSError) as error:
        print(f"Не удается прочитать БД: {error}")
        return {}


def save(hashes):
    with open(DATABASE, "w", encoding="utf-8") as file:
        json.dump(hashes, file, indent=4, ensure_ascii=False)


def pathreq():
    return input("Введите путь до файла: ").strip().strip('"')


def calculate():
    path = pathreq()

    try:
        res = ctrlhash(path)
        print("\nSHA-256:")
        print(res)
    except (FileNotFoundError, PermissionError, OSError) as error:
        print(f"Файла не существует, или у вас нет прав на доступ к нему: {error}")


def saveout():
    path = pathreq()

    try:
        res = ctrlhash(path)
        hashes = load()
        hashes[path] = res
        save(hashes)

        print("\nКонтрольный хэш сохранен.")
        print(f"SHA-256: {res}")
    except (FileNotFoundError, PermissionError, OSError) as error:
        print(f"Файла не существует, или у вас нет прав на доступ к нему: {error}")


def check():
    path = pathreq()
    hashes = load()

    if path not in hashes:
        print("Хэш этого файла не сохранен.")
        return

    try:
        current_hash = ctrlhash(path)
        saved_hash = hashes[path]

        print("\nПроверка целостности:")
        if current_hash == saved_hash:
            print("Файл не изменялся.")
            print("Контрольный и нынешний кэш совпадают.")
        else:
            print("ВНИМАНИЕ: Файл был подвергнут изменениям")
            print("Нынешний и сохраненный хэш не совпадают.")
    except (FileNotFoundError, PermissionError, OSError) as error:
        print(f"Файла не существует, или у вас нет прав на доступ к нему: {error}")


def saved():
    hashes = load()

    if not hashes:
        print("\nНет сохраненных файлов.")
        return

    print("\nСохраненные файлы:")
    for path, hash in hashes.items():
        print(f"\nФайл: {path}")
        print(f"SHA-256: {hash}")


def delete():
    hashes = load()

    if not hashes:
        print("\nThe saved-file list is empty.")
        return

    print("\nСохраненные файлы:")
    for path in hashes:
        print(f"- {path}")

    path = input("\nВведите путь файла, который хотите удалить: ").strip().strip('"')

    if path in hashes:
        del hashes[path]
        save(hashes)
        print("Сохраненный хэш был удален.")
    else:
        print("Файл не найден в базе данных.")

def ls():
    for item in os.listdir():
        print(item)
