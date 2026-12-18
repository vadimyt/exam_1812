# Для --values используйте type=int, nargs="+".
# Флаг --replace задаётся через action="store_true".
# Для K=0 сравните правые границы срезов -k и len(values) - k.


def print_list(values):
    if len(values) == 0:
        print("EMPTY")
    else:
        for i in range(len(values)):
            if i > 0:
                print(" ", end="")
            print(values[i], end="")
        print()
