
# try:
#     d={"Андрій": "6-9", "Наталка": "10-13", "Максим": "14-16"}
#     us_name=input("Введіть ім`я:")
#     print(d[us_name])
# except:
#     print("Імені не знайдено")
# 2
# text = input("Введіть число : ")
# try:
#     number = int(float(text))
#     print(number)
# except:
#     print("Ви ввели не число")

class FileMissingError(Exception):
    def __str__(self):
        return "Файл за вказаним шляхом не існує!"

def read_file(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            content = file.read()
            print("Вміст файлу:")
            print(content)
    except FileNotFoundError:

        raise FileMissingError

path = input(r"Введіть шлях до файлу: ")

try:
    read_file(path)
except FileMissingError as e:
    print(e)
