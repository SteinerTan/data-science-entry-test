def swap(x, y):
    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """
  
    if isinstance(x, (int, float)) and isinstance(y, (int, float)):  #If x is  numeric and y is numeric
        return (y, x)

    elif isinstance(x, (int, float)) and isinstance(y, (int, float)) is False:  #If x is non numeric and y is non numeric
        return -1

    else:    #Case 3
        return("Only one of the inputs is numeric")
        
# Task 2
# Invoke the function "swap" using the following scenarios:
# - "Apple", 10
# - 9, 17

x=swap("Apple",10)
y=swap(9,17)

print(x)
print(y)