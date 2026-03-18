# a = input("Enter string: ")
# count = 0
# special_chars = " !@#$%^&*"

# for char in a:
#     if char in special_chars:
#         count += 1

# print(count)

# Another way
import re # Regular expression package
var="gasgg54@#vscsd!s*"
count=0
for i in var:
    z=ord(i) # Converts string in ASCII value
    if z>=97 and z<=122:
        continue
    elif z>=48 and z<=57:
        continue
    else:
        count+=1
print(count)
