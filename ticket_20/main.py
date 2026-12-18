# Флаг --unmatched задаётся через action="store_true".
# Для обоих параметров со списками: type=int, nargs="+", required=True.


def print_list(values):
    if len(values) == 0:
        print("EMPTY")
    else:
        for i in range(len(values)):
            if i > 0:
                print(" ", end="")
            print(values[i], end="")
        print()
