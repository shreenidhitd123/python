# Program to find the second largest number in a list using python programming language 

numbers = [10, 25, 8, 45, 30, 15]

unique_numbers = list(set(numbers))
unique_numbers.sort()

if len(unique_numbers) >= 2:
    print("Second largest number:", unique_numbers[-2])
else:
    print("Second largest number does not exist")
