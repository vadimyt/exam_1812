import argparse

# Передавайте функцию без вызова: measure(quick, data, r).
# Для измерений используйте import time и time.perf_counter().


# Пример вспомогательной функции для вашего test_main.py.
# Внутри метода теста создайте seen = [] и объявите функцию:
# def record(a):
#     seen.append(a[:])
#     a.sort()
# Затем передайте record в measure. В тесте разрешён list.sort().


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
    parser.add_argument('--repeat', type=int, required=True)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    # Проверьте ограничения и вызовите свои функции.


if __name__ == "__main__":
    main()
