from modules import *


while True:
    print("Верификатор целостности файлов by nothingdev\n")
    print("1. Содержимое текущей директории")
    print("2. Посчитать хэш файла")
    print("3. Сохранить контрольный хэш")
    print("4. Проверить целостность файла")
    print("5. Показать сохраненные файлы")
    print("6. Удалить сохраненный хэш")
    print("7. Завершить программу")
    choice = input("Выберите операцию (1-6): ").strip()

    if choice == "1":
        ls()
    elif choice == "2":
        calculate()
    elif choice == "3":
        saveout()
    elif choice == "4":
        check()
    elif choice == "5":
        saved()
    elif choice == "6":
        delete()
    elif choice == "7":
        print("\nПрограмма завершена.")
        break
    else:
        print("\nНеверный ввод. Введите цифру от 1 до 6.")
