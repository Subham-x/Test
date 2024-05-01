# count no of word present in a string and count how many word starting with char s

input_str = input("Enter a string:")
word_count = 0
in_word = False
s_count = 0

length = len(input_str)

for i in range(length):
    if input_str[i] != " ": 
        if in_word == False:
            word_count += 1
            in_word = True
            if input_str[i] == "S" or input_str[i] == "s":
                s_count += 1
        
    else:
        in_word = False

print("Word Count:", word_count, "\nTotal no. of words starting with s:", s_count)


# If the current character is not a space, it means we are inside a word:
#   - If in_word is False, it means we are encountering a new word.
#       - Increment the word count (word_count++).
#       - Set in_word to True to indicate that we are now inside a word.
#   - If in_word is already True, it means we are still inside the same word, so no action is needed.

# If the current character is a space, it means the word has ended:
#   - Set in_word to False to indicate that we are no longer inside a word.


""" 
if its not space WordCount +1, 
if we hit space word ends? 0   

if input_str[i] != "space" -> mean word is encountered not a space
    if in_word==False, then count_word++ and make in_word=True
        if in_word=True it will count that word as 1, until it encountered -> a space and then new letter (not a space)
    if input_str[i] == "space", then in_word = False, word is ended


"""