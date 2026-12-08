import random

# всі умови щодо правильності введених користувачем значень перевіряються у циклі while True, 
# із використанням конструкції try-except для обробки помилок введення. 
def get_numbers_ticket(min, max, quantity):
    return random.sample(range(min, max + 1), quantity) 


# побачив умову про пустий список надто пізно, коли все інше написав уже.. 
# ліньки було придумувати як усе переробити, тому просто додав окрему функцію, яка повертає пустий список.
# оскільки одна із умов у завданні була про те, що якщо користувач введе неправильні значення, 
# то функція повинна повернути пустий список, я створив окрему функцію get_empty_list(), яка повертає пустий список. 
def get_empty_list():
    return []


# блок спілкування із користувачем, більшість коду стосується саме виведення тексту, тому так наче багато всього
while True:
    try:
        min = int(input("Enter the minimum number (1-1000): "))
        if min < 1 or min >= 1000:
            ticket = get_empty_list()
            print(f"Sorry, you will not have any numbers if min values is wrong, have a look at the empty list: {ticket}")
            print("Minimum number must be at least 1 and less than 1000.")
            print("Please enter the correct minimum number.")
            continue
        max = int(input("Enter the maximum number (1-1000): "))
        if max < min or max > 1000:
            ticket = get_empty_list()
            print(f"Sorry, you will not have any numbers if max values is wrong, have a look at the empty list: {ticket}")
            print(f"Maximum number must be at least bigger than the {min} and less than 1000. Please try to start again and enter the correct minimum/maximum numbers.")
            continue
        quantity = int(input("Enter the number of tickets to generate: "))
        if quantity not in range(min, max + 1):
            ticket = get_empty_list()
            print(f"Sorry, you will not have any numbers if quantity values is wrong, have a look at the empty list: {ticket}")
            print(f"Quantity must be at least bigger than the {min} and less than or equal to {max}.")
            print("So enter all values from the beginning again please, and don't forget to follow the recommendations this time !")
            continue   
        else:
            print(f"Thank you so much! You have entered all values correctly. Let's proceed and check what will happen. Your values are min= {min}, max= {max}, quantity= {quantity}. Now I will try to generate numbers for you.")
        break
    except ValueError:
        ticket = get_empty_list()
        print(f"Sorry, you will not have any numbers if min values is wrong, have a look at the empty list  : {ticket}")
        print("Please enter valid integers for minimum, maximum, and quantity OR type 'exit' to quit the program.")
        if input("Type 'exit' to quit or press Enter to continue: ").lower() == 'exit':
            exit()
    
# Основний блок коду для генерації, сортування та виведення списку чисел    
try:
    ticket = sorted(set(get_numbers_ticket(min, max, quantity))) 
# повернутий результат виконання функції загорнув у множину щоб забезпечити унікальність номерів і потім відсортував
    print(f"Your numbers are: {ticket}")
    print("Thank you for using the program! If you want to generate more numbers, please restart the program and enter new values.")
except ValueError as e:
# якщо користувач введе кількість квитків, яка перевищує можливий діапазон унікальних чисел між мінімальним і максимальним значенням, буде згенеровано ValueError. У цьому випадку програма виведе повідомлення про помилку та запропонує користувачеві почати програму заново та ввести правильні значення.
    print(f"An error occurred: {e}. Please ensure that the quantity of numbers requested does not exceed the possible range of unique numbers between {min} and {max}. Start the program again and enter valid values if you want to try again.")