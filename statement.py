# to check if a number is between 1 and 100
num = int(input("Enter a number:"))
if num> 0 and num < 100:
    print(f"{num} is between 1 and 100.")
else:
    print(f"{num} is NOT between 1 and 100.")
    
# to check if a number is even or odd
num=int(input("Enter a number"))
if num%2==0:
    print("The given number is even")
else:
    print("The given number is odd")
 
 #to ask the user for a number in the range of 1 to 12   
months = ["January", "February", "March", "April", "May", "June", 
          "July", "August", "September", "October", "November", "December"]
num = int(input("Enter a number between 1 and 12: "))

if 1 <= num <= 12:
    print(months[num - 1])
else:
    print("Error: Please enter a number between 1 and 12 only.")

# ask user to enter their marks and print the corresponding grade 
marks=float(input("Enter your marks: "))

if marks < 25:
    print("grade F")
elif marks < 45:
    print("grade E")
elif marks < 50:
    print("grade D")
elif marks < 60:
    print("grade C")
elif marks < 80:
    print("grade B")
else:
   print("Grade A")
   
# to check if a number is divisible by 7 or not
num=int(input("Enter a number"))
if num%7==0:
    print("The given number is divisible by 7")
else:
    print("The given number is not divisible by 7")
 
 
 #program to accept two numbers and mathematical operators and perform the  operation accordingly
    def calculate(num1, num2, operator):
     if operator == "+":
        return num1 + num2
     elif operator == "-":
        return num1 - num2
     elif operator == "*":
        return num1 * num2
     elif operator == "/":
        if num2 != 0:
            return num1 / num2
        else:
            return "Error: Cannot divide by zero!"
     else:
        return "Error: Invalid operator!"
    
num1 = float(input("Enter First Number: "))
num2 = float(input("Enter Second Number: "))
operator = input("Enter operator (+, -, *, /): ")

result = calculate(num1, num2, operator)
print(f"Your Answer is: {result}")   


# to check if a person is eligible for a loan
salary=int(input("Enter your salary"))
credit_score=int(input("Enter your credit score"))
if salary >=50000 and credit_score >=700:
    print("Eligible")
else:
    print("Not eligible")
    

 # to check if a number is a multiple of 3, 5 or both   
a=int(input("Enter an integer:"))
if a%3==0 and a%5==0:
    print("FizzBuzz")
elif a%5==0:
    print("Buzz")
elif a%3==0:
    print("Fizz")
else:
    print("a")
    
#to check if a character is a vowel or consonant
word=input("Enter a character").lower()
if word in "aeiou":
    print("The character is vowel")
else:
    print("The character is consonant")
    
# to check if a number is positive, negative or zero
marks = float(input("Enter your marks: "))

if marks >= 90 and marks <= 100:
    print("Grade: A")
elif marks >= 80 and marks <= 89:
    print("Grade: B")
elif marks >= 70 and marks <= 79:
    print("Grade: C")
elif marks < 70:
    print("Grade: Fail")
else:
    print("Invalid marks! Please enter marks between 0 and 100")
    
# to check if a person is a child, teenager or adult based on their age  
age=int(input("Enter your age:"))
if age<13 :
    print("Child")
elif 13<=age<=19:
    print("Teenager")
else: #age>19
    print("Adult")
    
# to check if a character is uppercase, lowercase, digit or other character   
char = input("Enter a character: ")

if char.isupper():
    print("Uppercase")
elif char.islower():
    print("Lowercase")
elif char.isdigit():
    print("Digit")
else:
    print("Other character (special symbol or space)")
    
# to check if a traffic light color is red, yellow or green and print the corresponding message
color=input("Enter a color (Red,Yellow,Green):")
if color=="Red":
    print("Stop")
elif color=="Yellow":
    print("Get Ready")
elif color=="Green":
    print("Go")
else:
    print("Invalid color")
  
# to check if a person is eligible for a job based on their age and experience  
a=int(input("Enter your age"))
b=int(input("Enter your experience"))
if a>18 and b>=2:
    print("Eligible")
else:
    print("Not eligible")

# to check if a number is prime or not
temp = float(input("Enter the temperature in °C: "))

if temp > 30:
    print("It's hot, stay hydrated!")
elif 15 <= temp <= 30:
    print("Enjoy the weather!")
else:  # temp < 15
    print("It's cold, wear warm clothes!")
    
# to check the price of a menu item based on user input
item = input("Enter menu item (Pizza, Burger, Pasta): ")

if item == "Pizza":
    print("$10")
elif item == "Burger":
    print("$7")
elif item == "Pasta":
    print("$8")
else:
    print("Item not found! Please choose from Pizza, Burger, or Pasta")
    
 # to check if a person is selected for a basketball team based on their height
    h=float(input("Enter your height in feet:"))
    if h>=6:
     print("Selected")
    else:
     print("Not selected")
   
# to check if a person is allowed to vote based on their age 
a = int(input("Enter your age"))
if a>=18:
    print("Allowed")
else:
    print("Not allowed")
    
# to check if a person is eligible for a senior citizen discount based on their age
username = input("Enter username: ")
password = input("Enter password: ")

if username == "admin" and password == "password123":
    print("Access Granted")
else:
    print("Access Denied")
    
 # to check if a number is a multiple of 3, 5 or both   
month = int(input("Enter month number (1-12): "))

if month == 12 or month == 1 or month == 2:
    print("Winter")
elif month == 3 or month == 4 or month == 5:
    print("Spring")
elif month == 6 or month == 7 or month == 8:
    print("Summer")
elif month == 9 or month == 10 or month == 11:
    print("Autumn")
else:
    print("Invalid month! Please enter a number between 1 and 12")
