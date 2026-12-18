import argparse

# rng = random.Random(seed)  # после import random

def print_log(log):
    pairs = []
    for i in range(len(log)):
        pairs.append(str(log[i][0]) + ":" + str(log[i][1]))
    print_list(pairs)


def swap(a, i, j):
    temp = a[i]
    a[i] = a[j]
    a[j] = temp


def print_list(values):
    if len(values) == 0:
        print("EMPTY")
    else:
        for i in range(len(values)):
            if i > 0:
                print(" ", end="")
            print(values[i], end="")
        print()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--values', type=int, nargs='+', required=True)
    parser.add_argument('--fixed', type=int, nargs='+')
    parser.add_argument('--seed', type=int, required=True)
    parser.add_argument('--undo', action='store_true')
    args = parser.parse_args()
    # Проверьте ограничения и вызовите свои функции.


if __name__ == "__main__":
    main()
