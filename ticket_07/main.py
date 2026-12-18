# Для --values используйте type=int, nargs="+".
# Флаг --keep-negative задаётся через action="store_true".
# Параметр --keep-negative доступен как args.keep_negative.


def print_list(values):
    if len(values) == 0:
        print("EMPTY")
    else:
        for i in range(len(values)):
            if i > 0:
                print(" ", end="")
            print(values[i], end="")
        print()
