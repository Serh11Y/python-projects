from pathlib import Path #імпортуємо Path для доступу до файлу

file_name = Path(__file__).parent / 'cats_information.txt' #відкриття файлу із будьякої папки де і файл з кодом

#оголошуємо функцію де і буде виконуватись уся магія
def get_cats_info(path):
    
    try: #якщо файлу немає треба вивести повідомлення в консоль
        with open(file_name, 'r', encoding='utf-8') as file:
            list_needs_to_be_returned = []#ініціалізція пустого списку
            for line in file:
                dict = {"id":"","name":"","age":""} #ініціалізація ключів словника із пустими значеннями
                value1, value2, value3 = line.split(",") #готуємо майбутні значення для словника порядково
                dict["id"], dict["name"], dict["age"] = value1, value2, value3 #записуємо значення поточного рядка в словник
                list_needs_to_be_returned.append(dict) #зберігаємо значення словника в списку оскльіки ці значення зникнуть під час наступного проходження циклу      
            result = list_needs_to_be_returned #коли "робочий" список буде повністю сформований після закінчення циклу присвоюємо його вміст "чистовому" списку    
            return result #функція має повертати список - повернтаємо чистовий список
    except FileNotFoundError:
        print(f"File not found: {file_name}")

#основне тіло програми, де ми через вивід на екран викликаємо функцію         
print(f"result of home work task 2 is {get_cats_info(file_name)}")