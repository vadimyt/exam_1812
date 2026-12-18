# Для --values используйте type=int, nargs="+".
# Флаг --indices задаётся через action="store_true".
# Индексы в ответе относятся к исходным числам.


def print_list(values):
    if len(values) == 0:
        print("EMPTY")
    else:
        for i in range(len(values)):
            if i > 0:
                print(" ", end="")
            print(values[i], end="")
        print()
