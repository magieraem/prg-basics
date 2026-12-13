def find_min(arr):
    min_item = arr[0]
    for item in arr:
        if item < min_item:
            min_item = item
        else:
            continue
    return min_item
            
def find_max(arr):
    max_item = arr[0]
    for item in arr:
        if item > max_item:
            max_item = item
        else:
            continue
    return max_item

arr = [-15, 8, -31, 47, -2, 19]
print(find_min(arr))
print(find_max(arr))