from pathlib import Path
# імпортуємо відповідний модуль
# вказуємо шлях до файлу з даними про зарплати співробітників через ініціалізцію нової змінної
# файл прив'язати треба до папки в якій лежить сам файл та оцей код, 
# щоб програма працювала будь де на будь якому комп'ютері і середовищі де б не запускалась
file_name = Path(__file__).parent / 'test_file_with_salary_examples.txt'
dict = {"id":"","name":"","age":""}


def total_salary(path):

    total = 0.0
    number_of_employees = 0
    try:
        with open(file_name, 'r', encoding='utf-8') as file:
            
            for line in file:
                try:
                    salary = float(line.split(',')[1].strip()) 
                    # розрізаємо кожен рядок файлу по роздільку "кома" та беремо із списка 1й елемент
                    # тобто не нульовий а той що іде другим по списку, який є зарплатою співробітника
                    total += salary
                    number_of_employees += 1
                except (ValueError, IndexError):
                    print(f"Invalid salary value: {line.strip()}")
                
    except FileNotFoundError:
        print(f"File not found: {file_name}")
    except Exception as e:
        print(f"An error occurred: {e}")
    try:
        return total, round(total / number_of_employees, 2)
    #якщо файл порожній то ні зарплат ні співробітників не буде і виникне помилка ділення на нуль
    # тому обробляємо цю помилку щоб не було проблем з виконанням програми
    except ZeroDivisionError:
        return total, 0


# викликаємо функцію total_salary та виводимо на екран результати роботи функції
total, average = total_salary(file_name)
print(f"What function returns: {total, average}")
print(f"Total salary: {total}")
print(f"Average salary: {average}")

# мені чомусь захотілось раптом щоб програма писала скільки людей в списку
# але я про це подумав уже в самому кінці і не хотів усе переписувати 
# із оголошенням глобальної змінної всередині функції
# тому вийшов внизу лінивий варіант із повторенням РАУНДа двічі.. не дуже гарно але ж ми вчимось..
try:
    how_many_people = round(total / average)
except ZeroDivisionError:
    how_many_people = 0
print(f"Number of employees: {how_many_people} listed in file")
print("Thank you for using our services! Bye-bye!")