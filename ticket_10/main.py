import argparse

# range(start, end + 1, step) не добавляет end, если шаг через него перескочил.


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
    parser.add_argument('--a', type=int, required=True)
    parser.add_argument('--b', type=int, required=True)
    parser.add_argument('--start', type=int, required=True)
    parser.add_argument('--end', type=int, required=True)
    parser.add_argument('--step', type=int, required=True)
    parser.add_argument('--longest', action='store_true')
    args = parser.parse_args()
    # Проверьте ограничения и вызовите свои функции.


if __name__ == "__main__":
    main()
