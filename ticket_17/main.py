# Для --values используйте type=int, nargs="+".
# Флаг --by-value задаётся через action="store_true".
# Параметр --by-value доступен как args.by_value.


def print_list(values):
    if len(values) == 0:
        print("EMPTY")
    else:
        for i in range(len(values)):
            if i > 0:
                print(" ", end="")
            print(values[i], end="")
        print()
