def update_dictionary(dct, key, value):
    """
    Task 1
    - Create a function that updates a dictionary (dct) with a new key-value pair.
    - If the key already exists in dct, print the original value, then update its value.
    - Return the updated dictionary.
    """
    if key in dct:
        print(dct[key])
        dct.update({key:value})
        return dct
    else:
        dct.update({key:value})
        return dct

# Task 2
# Invoke the function "update_dictionary" using the following scenarios:

# - {"age": 25}, "age", 26
dct = {}
output1=update_dictionary(dct,"name","Alice")
print(output1)

# - {"age": 25}, "age", 26
dct = {"age":25}  #Defining original dictionary
output2=update_dictionary(dct,"age",26)   #Updating the dictionary
print(output2)



