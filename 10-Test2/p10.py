def f(array):
    row = min(array)
    row_idx = array.index(row)
    column_idx = row.index(min(row))
    return row_idx == column_idx
