def sumin_row(array2D, i):
    return sum(array2D[i])
    
def sumin_column(array2D, i):
    sum_column = 0
    for row in array2D:
            sum_column += row[i]
    return sum_column
        
def f(arr):
    for i in range(len(arr)):
        if sumin_row(arr, i) != sumin_column(arr, i):
           return False
    return True


if __name__ == "__main__":
    print(f([[3,7,2],[4,2,5],[9,2,1]]))