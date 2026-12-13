#5
def mean(arr):
    sum=0
    for item in arr:
        sum += item
    return sum//len(arr)

#6
def mean_while(arr):
    sum =0
    i = len(arr)-1
    while i >= 0:
        sum += arr[i]
        i-=1
    return sum//len(arr)

arr = [15, 8, 31, 47, 2, 19]
print(mean(arr))
print(mean_while(arr))
