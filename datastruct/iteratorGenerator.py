s = [1,2,3,4,5]

siter = iter(s)

while True:
    try:
        print(next(siter))
    except StopIteration:
        break

