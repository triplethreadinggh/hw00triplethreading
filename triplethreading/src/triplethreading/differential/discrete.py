#x = [3, 4, 17]
#t = [1, 2, 3]

#v = [0, 0, 0]

def diff(t, x):

    #Check the length of array
    if(len(x) != len(t)):
        print("Array have different lengths")
        return

    for i in range(len(t)):
        if(i == 0):
            v[i] = x[i]/t[i]
            #print(v)
        else:
            v[i] = (x[i] - x[i-1]) / (t[i] - t[i-1]) 
            #print(v)

#diff(t, x)

#print(v)
