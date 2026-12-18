import argparse

# Обе границы rng.randint(a, b) включены. Для --one-miss используйте args.one_miss.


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
    parser.add_argument("--min", type=int, required=True)
    parser.add_argument("--max", type=int, required=True)
    parser.add_argument("--left", type=int, required=True)
    parser.add_argument("--right", type=int, required=True)
    parser.add_argument("--count", type=int, required=True)
    parser.add_argument("--length", type=int, required=True)
    parser.add_argument("--seed", type=int, required=True)
    parser.add_argument("--one-miss", action="store_true")
    args = parser.parse_args()
    # Проверьте ограничения и вызовите свои функции.


if __name__ == "__main__":
    main()
