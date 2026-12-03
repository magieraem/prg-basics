###
# Prints employees employed in a specified position.
#

# Employee List
file_name = 'it_company.txt'

# Position
job_title = 'Software Engineer'

with open(file_name, 'r') as file:
    index = 0
    for line in file:
        if job_title in line:
            index += 1
            print(f"{index}. {line.strip()}")