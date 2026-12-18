import argparse

# Индекс в текущем списке может отличаться от исходного. Сохраняйте оба.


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
    parser.add_argument('--count', type=int, required=True)
    parser.add_argument('--budget', type=int)
    args = parser.parse_args()
    # Проверьте ограничения и вызовите свои функции.


if __name__ == "__main__":
    main()
