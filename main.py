# Write a program to understand how the value error exception works?
try:
    num_1 = int(input("Enter a number: "))
    num_2 = int(input("Enter a number: "))
    print(num_1, num_2)
except Exception as err: 
    print("Exception occurred by", err)
finally:
    print("Code complete.")

