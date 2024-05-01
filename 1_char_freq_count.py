# wap to count frequency of a character in string

str = input("Enter a string: ")
match = input("Enter a character to check frequency: ")
count = 0
i = 0

while i < len(str): 
    if str[i] == match: 
        count +=1
    i += 1

print("Character to count:", match, "| Frequency:", count)
