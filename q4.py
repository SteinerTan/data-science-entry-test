def string_reverse(s):
    """
    Task 1
    - Create a function that reverses a given string (s).
    - s must be a string.
    - Return the reversed string.
    """
    if isinstance(s,str):   #Ensuring it only operates on a str type 
        s = ''.join(reversed(s))    #Tidied code with the reverse function. 
        return s

# Task 2
# Invoke the function "string_reverse" using the following scenarios:
# - "Hello World"
# - "Python"

x = "Hello_World"
y = "Python"
case1=string_reverse(x)           #defining the output of x through the function as case1
print(case1)

case2=string_reverse(y)           #defining the output of x through the function as case2
print(case2)

