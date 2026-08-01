
# This program calculates the length of a string using recurtion.
text1 = input("Enter a string:") # Asks user to enter a string
result = 0                  # Creates the empty variable result
def calculate_length(text1):# Creates a function called calculate_length
    global result    # this tells python to use the result variable created outside the function
    if len(text1)==0:
        return result  # Returns the number of characters in the string
    else:
        result = result + 1  # Adds 1 for the first charcter 
        return calculate_length(text1[1:]) # text1[1:] means all characters except the first character. 
                                           #The function calls itself with the shorter string. This is recursion.
    

print(calculate_length(text1)) # Prints the length of the string