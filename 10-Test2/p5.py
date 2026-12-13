
def f(first_letter, last_letter):
    counter = 0
    with open('10-Test2/data.txt', 'r') as file:
        words = file.read().split()
    for word in words:
        if word.startswith(first_letter) and word.endswith(last_letter):
            counter+=1
    return counter

if __name__ == "__main__":
    print(f("w", "d"))