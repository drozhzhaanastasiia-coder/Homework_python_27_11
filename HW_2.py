#ДЗ_3, часть 1
phrase = str(input ("Введите три числа через пробел: "))

numbers = [int(num) for num in phrase.split()] 

def multiply_by_two(nums):
    result = []
    for num in nums:
        result.append(num * 2)
    return result

doubled = multiply_by_two(numbers)
print("Введеные числа:", numbers)
print("Числа * 2:", doubled)


#ДЗ_3, часть 2
import json

name = input("Введите ФИО студента: ")
age = int(input("Введите возраст студента: "))
marks_input = input("Введите оценки студента через пробел: ")
marks = [int(mark) for mark in marks_input.split()]

student = {
    "ФИО": name,
    "Возраст": age,
    "Оценки": marks
}
with open("student.json", "w", encoding="utf-8") as file:
    json.dump(student, file, ensure_ascii=False, indent=4)

with open("student.json", "r", encoding="utf-8") as file:
    student_data = json.load(file)

print("Данные студента из файла:")
print(f"ФИО: {student_data['ФИО']}")
print(f"Возраст: {student_data['Возраст']}")
print(f"Оценки: {student_data['Оценки']}")


#ДЗ_3, часть 3
print("Приветствую тебя в калькуляторе")

try:
    num1 = float(input("Введите первое число: "))
except ValueError:
    print("Вы не ввели число")
    exit() 
    
try:
    num2 = float(input("Введите второе число: "))
except ValueError:
    print("Вы не ввели число")
    exit() 
operation = input("Выберите операцию (+, -, *, /): ")
    
if operation == "+":
    result = num1 + num2
    print(f"{num1} + {num2} = {result}")
        
elif operation == "-":
    result = num1 - num2
    print(f"{num1} - {num2} = {result}")
        
elif operation == "*":
    result = num1 * num2
    print(f"{num1} * {num2} = {result}")
        
elif operation == "/":
    if num2 == 0:
        print("На ноль делить нельзя")
    else:
        result = num1 / num2
        print(f"{num1} / {num2} = {result}")
            
else:
    print("Неправильная операция! Используйте +, -, *, /")