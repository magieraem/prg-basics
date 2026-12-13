def f(arr):
    row_sums = [sum(row) for row in arr]
    col_sums = [sum(row[i] for row in arr) for i in range(len(arr))]
    return row_sums == col_sums