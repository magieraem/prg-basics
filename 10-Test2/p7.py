import re

def valid_user(user):
    return re.match(r"^[a-z0-9_]{4,12}$", user) is not None

def f(array):
    counter = 0
    for item in array:
        if valid_user(item):
            counter +=1
    return counter

if __name__ == "__main__":
    print(f(["uek","water_7_x","anna.may","a_b_c_d_e_f"]))