# Флаг --counts задаётся через action="store_true".
# parser.add_argument("--eq", type=int, nargs=3, action="append", required=True)


def print_list(values):
    if len(values) == 0:
        print("EMPTY")
    else:
        for i in range(len(values)):
            if i > 0:
                print(" ", end="")
            print(values[i], end="")
        print()
