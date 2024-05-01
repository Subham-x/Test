# wap to check if a string is palindrome or not by slising opearator

input_str = input("Enter a string: ")
# input_str = "asdfghjk"

length = len(input_str)
match = input_str[::-1]
# print (match)

if input_str == match:
    print(input_str, "is a pallindrome")
else: 
    print(input_str, "not a pallindrome")
