# name =ahmed
name = input("What is your name? ")
item = input("What would you like to order? ")
quantity = int(input("How many? "))
price = float(input("Price of one: "))
birth_year = int(input("What year were you born? "))

total = quantity * price

print("Hello,", name)
print("Order", item, quantity, sep=" | ")
print("Total:", total)
print("Thank you...", end=" ")
print("welcome again!")
print("Receipt\n------------")
print("You are about", 2026 - birth_year, "years old")
age = int(input("Enter your age: "))
print(age + 1)
student_name = input("name: ")
amount = 2000
rate = 0.1
final_amount = amount - amount * rate
print(student_name, final_amount)