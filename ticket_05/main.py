# Для --values используйте type=int, nargs="+".
# parser.add_argument("--exact", action="store_true")


def print_list(values):
    if len(values) == 0:
        print("EMPTY")
    else:
        for i in range(len(values)):
            if i > 0:
                print(" ", end="")
            print(values[i], end="")
        print()
