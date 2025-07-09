def print_A():
    for i in range(5):  # assuming a height of 5 for the pattern
        if i == 0:  # for the first row, print '*' in both columns
            print("*" + "*" + "*")
        elif i == 2:  # for the middle row, print '*' in both columns
            print("*" + "*" + "*")
        else:  # for other rows, print '*' in the first and last columns
            print("*" + " " + "*")

print(print_A)