# Для --eps используйте type=float. Без параметра args.eps равен None.

# math.isfinite(x) проверяет, что x конечно. Сначала выполните import math.


def print_list(values):
    if len(values) == 0:
        print("EMPTY")
    else:
        for i in range(len(values)):
            if i > 0:
                print(" ", end="")
            print(values[i], end="")
        print()
