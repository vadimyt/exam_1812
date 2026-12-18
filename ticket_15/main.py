# Для --values используйте type=int, nargs="+".
# Флаг --finish задаётся через action="store_true".
# Ранг начинается с 1, индекс элемента в списке — с 0.


def print_list(values):
    if len(values) == 0:
        print("EMPTY")
    else:
        for i in range(len(values)):
            if i > 0:
                print(" ", end="")
            print(values[i], end="")
        print()
