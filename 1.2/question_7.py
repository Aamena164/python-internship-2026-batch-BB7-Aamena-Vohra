# numbers = [10, 15, 20, 25, 30, 35]

# total = 0

# for number in numbers:
#     if number % 2 == 1:
#         total += number

# print("Even Sum:", total)

numbers = [10, 15, 20, 25, 30, 35]

total = 0

for number in numbers:
    if number % 2 == 0:
        total += number

print("Even Sum:", total)

#To calaculate sum of even if number % 2 == 0: should be used if we use if number % 2 == 1: sum of odd number will be calculated
   
   