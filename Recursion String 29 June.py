
#This program reverses the string entered by the user using a recursive function.

text1 = input("Enter a string:")
result = ""                           #Creates an empty string to store the reversed text.
def reverse_string(text1):            # Creates a function called reverse_string. It receives one value called text1. 
    global result                     #This tells Python to use the result variable created outside the function
    if len(text1)==0: 
        return result
    else:
        result = result+text1[-1]     #text1[-1] means the last character of the string.
                                      #That character is added to result.
        return reverse_string(text1[:-1])   #text1[:-1] means all characters except the last character.
                                            #The function calls itself again using this shorter string.
                                            #A function calling itself is called recursion.

print(reverse_string(text1))    #This starts the reverse_string() function.
                                #When the function finishes, print() displays the reversed string.
