def f(expression):
    stack = []
    for item in expression.split():
        if item == "+" or item == "-":
            b = stack.pop()
            a = stack.pop()
            if item == "+":
                stack.append(a+b)
            else:
                stack.append(a-b)
        else:
            stack.append(int(item))
    return stack.pop()
        

if __name__ == "__main__":
    print(f("2 6 + 4 5 - +"))