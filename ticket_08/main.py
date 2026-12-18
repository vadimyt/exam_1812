# Для --values используйте type=int, nargs="+".
# Флаг --positions задаётся через action="store_true".
# Для доступа к числу и его позиции используйте values[i] и i.


def print_list(values):
    if len(values) == 0:
        print("EMPTY")
    else:
        for i in range(len(values)):
            if i > 0:
                print(" ", end="")
            print(values[i], end="")
        print()
