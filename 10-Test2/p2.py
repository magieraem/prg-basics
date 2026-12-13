def f(arr):
    for number in arr:
        if arr.count(number) == 1:
            return number
    return