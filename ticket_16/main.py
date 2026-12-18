# Для --values используйте type=int, nargs="+".
# При срезе values[i:i + d] правая граница не включается.


def print_list(values):
    if len(values) == 0:
        print("EMPTY")
    else:
        for i in range(len(values)):
            if i > 0:
                print(" ", end="")
            print(values[i], end="")
        print()
