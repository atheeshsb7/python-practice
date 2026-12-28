## 1. Print a message
from itertools import count


print("welcome to python programming")

## 2. Add two numbers
def add_numbers(a, b):
    return a +b
print(add_numbers(5,10))

## 3. Find the larger number
def find_larger_number(a,b):
    if a>b:
        return a
    else:
        return b
print(find_larger_number(5,10))

## 4. Check whether a number is even or odd
num=7
if num%2==0:
    print("even number")
else:
    print("odd number")

## 5. Print numbers from 1 to 10
for i in range(1,11):
    print(i)


## 6. Print a list of values
values=[10,20,30,40,50]
for value in values:
    print(value)

## 7. Find the length of a string
def find_length(a):
    return len(a)
print(find_length("hello sdk"))

## 8. Reverse a string
def reverse_string(a):
    return a[::-1]
print(reverse_string("hello sdk"))

## 9. Count vowels    
def count_vowels(a):
    count=0
    for char in a:
        if char in "aeiou":
            count+=1
    return count
print(count_vowels("aeiou"))

## 10. Find the maximum value in a list
def find_maximum(a):
    return max(a)
print(find_maximum([10,20,30,40,50]))

## 11. Calculate the average
def calculate_average(a):
    return sum(a)/len(a)
print(calculate_average([10,20,30,40,50]))

## 12. Check for a palindrome
def check_palindrome(a):
    if a==a[::-1]:
        return True
    else:
        return False
print(check_palindrome("madam"))

## 13. Print a multiplication table
def multiplication_table(n):
    for i in range(1,11):
        print(f"{n}x{i}={n*i}")
multiplication_table(5)

## 14. Count elements in a list
def count_elements(a):
    return len(a)
print(count_elements([10,20,30,40,50]))

## 15. Convert Celsius to Fahrenheit
def celsius_to_fahrenheit(c):
    return(c*9/5)+32
print(celsius_to_fahrenheit(37))

## 16. Build a simple calculator
def calculator(a,b,operation):
    if operation=="add":
        return a+b
    elif operation=="subtract":
        return a-b
    elif operation=="multiply":
        return a*b
    elif operation=="divide":
        return a/b
print(calculator(10,5,"divide"))

## 17. Print the first 10 square numbers
def square_numbers(n):
    for i in range(1,n+1):
        print(i*i)
square_numbers(10)

## 18. Filter even numbers
def filter_even_numbers(a):
 even_numbers=[]
 for num in a:
     if num%2==0:
         even_numbers.append(num)
 return even_numbers
print(filter_even_numbers([1,2,3,4,5,6,7,8,9,10]))  

## 19. Check whether a number is positive, negative, or zero
def check_number(num):

    if num>0:
        print("positive number")
    elif num<0:
        print("negative number")
    else:
        print("zero number")
num=int(input("enter anumber:"))
check_number(num)

## 20. Create a simple grocery list program
def create_grocery_list():
 grocery_list=[]
 for i in range(3):
     item=input("enter an item to add to the grocery list:")
     grocery_list.append(item)
     return  grocery_list
print(create_grocery_list())



