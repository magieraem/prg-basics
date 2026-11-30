def read_from_file(name):
    with open(name, 'r') as file:
        content = file.read()
    return content

file_content = read_from_file('pets.txt')
file_lines = file_content.split()

for line in file_lines:
     i+=1
    print(line)