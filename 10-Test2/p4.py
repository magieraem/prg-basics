def f(subjects):
    best_name = None
    best_avg = None
    for name, grades in subjects.items():
        avg = sum(grades)/len(grades)
        if best_avg is None or avg > best_avg:
            best_avg = avg
            best_name = name
    return best_name