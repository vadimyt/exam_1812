# При чтении через input() конец ввода вызывает EOFError.


# В тестах можно передать iter(["5", "abc", "stop"]) вместо sys.stdin.
# Цикл for line in lines завершается сам при конце потока.


def print_list(values):
    if len(values) == 0:
        print("EMPTY")
    else:
        for i in range(len(values)):
            if i > 0:
                print(" ", end="")
            print(values[i], end="")
        print()
