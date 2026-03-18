
access = {"a":1 , "b":2}

# type1 -> simple iteration 

# print key
for i in access:
    print(i)
# or                    => keys()
for i in access.keys():
    print(i)

# print value =>  values()
for j in access.values():
    print(j)

# print both key , value at a time  => items()

for i,j in access.items():
    print(f"i : {i} , j : {j}")

