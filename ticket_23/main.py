# Флаг --full задаётся через action="store_true".
# В Python квадрат i записывается как i ** 2.


def print_list(values):
    if len(values) == 0:
        print("EMPTY")
    else:
        for i in range(len(values)):
            if i > 0:
                print(" ", end="")
            print(values[i], end="")
        print()
