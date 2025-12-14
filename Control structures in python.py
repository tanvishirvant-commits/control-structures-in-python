
#Task 1

number=int(input("Enter an integer:"))
if number % 2 == 0:
    print(f"{number} is an even number.")
else:
    print(f"{number} is an odd number.")

# Task 2
# sum of integers from 1 to 50 using a for loop.
total_sum=0
for i in range(1,51):
    total_sum +=i
print(f"The sum of numbers from 1 to 50 is:{total_sum}")