names = ['Genowefa', 'Onufry', 'Celestyna', 'Alojzy', 'Pankracy']

lon_count = len(names[0])
lon_name = names[0]
for name in names:
    if len(name) > lon_count:
        lon_count = len(name)
        lon_name = name

print(lon_name)