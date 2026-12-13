import json

def f(years, course, average_grade):
    with open('10-Test2/data.json', 'r', encoding='utf-8') as file:
        students = json.load(file)
    counter = 0
    for student in students:
        if student['age'] >= years:
            for c in student['studies']['courses']:
                if c['name'] == course:
                    grades = c['grades']
                    if len(grades) > 0 and sum(grades)/len(grades) >= average_grade:
                        counter +=1
    return counter

if __name__ == "__main__":
    print(f(21, "statistics", 4))