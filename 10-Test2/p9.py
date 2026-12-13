import csv
def f(value):
    counter = 0
    with open('10-Test2/data.csv', 'r') as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            if int(row[9]) >= value:
                counter +=1
    return counter

if __name__ == "__main__":
    print(f(9200))