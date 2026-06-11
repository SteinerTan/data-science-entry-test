def find_first_negative(lst):
    """
    Task 1
    - Create a function that finds the first negative number in a list (lst).
    - Return the first negative number if found, otherwise return "No negatives".
    - Use a while loop to implement this.
    """

    i = 0  # Start indexing from the first value in the list
    
    while i < len(lst):  #Keep runnning for all iteratuibs if the list
        if lst[i] < 0:
            return lst[i]  #Return the first negative and done
        i += 1   #keep going on to the next iteration if it doesn't return the negative

    return "No Negative"

# Task 2
# Invoke the function "find_first_negative" using the following scenario:
# - [3, 5, -1, 7, -2, 8]
# - [2, 10, 7, 0]

x = [3, 5, -1, 7, -2, 8]
y = [2, 10, 7, 0]

case1 = find_first_negative(x)
case2 = find_first_negative(y)

print(case1)
print(case2)


