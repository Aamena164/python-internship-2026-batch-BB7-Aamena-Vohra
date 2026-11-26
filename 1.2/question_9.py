# marks = [80, 75, 90, 65, 70]

# total = 0

# for mark in marks:
#     total = mark

# percentage = total / 500 * 100

# if percentage >= 35:
#     result = "PASS"
# else:
#     result = "FAIL"

# print("Total:", total)
# print("Percentage:", percentage)
# print("Result:", result)

marks = [80, 75, 90, 65, 70]

total = 0

for mark in marks:
    total += mark

percentage = total / 500 * 100

if percentage >= 35:
    result = "PASS"
else:
    result = "FAIL"

print("Total:", total)
print("Percentage:", percentage)
print("Result:", result)


#In The previous code total = mark was used to add marks. +=(plus  equal) shold useto get expected result
#It add value in format total=total+mark