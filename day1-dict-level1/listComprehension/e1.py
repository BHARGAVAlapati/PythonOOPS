
# multiply and add the nums in list with 2 and add itto new list

actual = [1,2,3,4,5]
li = []

for i in actual:
    g = i*2
    li.append(g)

print(li)
lc = [x*2 for x in actual]
print(lc)

# lambda recall or revise
def mul (q):
    return q * 3
result = lambda x : x**2
print(result(6))

