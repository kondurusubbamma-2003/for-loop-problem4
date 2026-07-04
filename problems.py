#1.Create a Python script that uses a for loop to iterate over a list of numbers, printing each number and its square.
num=[1,2,3,4,5]
for i in num:
  print("number",i,"square",i*i)

#2.Write a Python function that takes a string as input and uses a for loop to print each character in the string, along with its index.
def print_name(text):
    for i in range(len(text)):
        print("index",i,"character",text[i])
print_name("python")

#3.Use a for loop to find and print the sum of all even numbers in a given list of integers.
num=[1,2,3,4,5,6]
sum=0
for i in num:
    if i%2==0:
       sum+=i
print(sum)

#4.Implement a Python program that utilizes a for loop to iterate over a dictionary, printing each key-value pair.
student={"name":"maidhili","age":22,"cource":"python"}
for k,y in student.items():
    print(k,"=",y)

#5.Generate a list of numbers from 1 to 100 using a for loop, then use another loop to print the numbers that are divisible by 3 or 5.
num=[]
for i in range(1,100):
    num.append(i)
for i in num:
    if i%3==0 or i%5==0:
        print(i) 
