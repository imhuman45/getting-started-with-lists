L = [1, 3, 5, 8, 10, 4, 9, 15]
print("Original List: ", L)
count = 0
for i in L:
    count+= i 
aavg = count/len(L)
print("sum = ", count)
print("average = ", aavg)

L.sort()
print("Smallest element is: ", L[0])
print("Largest element is: ", L[-1])