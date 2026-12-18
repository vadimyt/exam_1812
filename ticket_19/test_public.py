import subprocess
import sys
import unittest


def check(case, args, expected, stdin=""):
    result = subprocess.run([sys.executable, "main.py"] + args.split(),
                            input=stdin, text=True, capture_output=True, timeout=5)
    if expected is None:
        case.assertNotEqual(result.returncode, 0, result.stderr)
        return
    case.assertEqual(result.returncode, 0, result.stderr)
    lines = result.stdout.splitlines()
    targets = expected.splitlines()
    case.assertEqual(len(lines), len(targets), result.stdout)
    for i, line in enumerate(lines):
        actual = line.split()
        target = targets[i].split()
        case.assertEqual(len(actual), len(target), line)
        case.assertEqual(actual, target)


class Task1(unittest.TestCase):

    def test_case_01(self):
        check(self, '--min 0 --max 4 --left 1 --right 3 --count 8 --length 3 --seed 4', '1 2 0 3 3 1\n3\n5')

    def test_case_02(self):
        check(self, '--min 2 --max 2 --left 0 --right 1 --count 3 --length 2 --seed 0', '2 2 2\n-1\n0')


class Task2(unittest.TestCase):

    def test_case_01(self):
        check(self, '--min 0 --max 4 --left 1 --right 3 --count 8 --length 3 --seed 4 --one-miss', '1 2 0\n0\n2')

    def test_case_02(self):
        check(self, '--min 2 --max 2 --left 0 --right 1 --count 1 --length 2 --seed 0 --one-miss', '2\n-1\n0')


if __name__ == "__main__":
    unittest.main()
