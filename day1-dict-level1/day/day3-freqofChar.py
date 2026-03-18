class Huh:
    name = "bhargav"
    dc = {}
    for i in name:
        if i not in dc:
            dc[i] = 1
        else:
            dc[i] += 1
        
    for i,j in dc.items():
        print (f"key :{i} , value : {j}")