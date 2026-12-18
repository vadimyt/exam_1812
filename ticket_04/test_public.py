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
        for j, value in enumerate(target):
            if (j == 2) and value not in ("NONE", "EMPTY"):
                case.assertAlmostEqual(float(actual[j]), float(value), delta=0.000001)
            else:
                case.assertEqual(actual[j], value)


class Task1(unittest.TestCase):

    def test_case_01(self):
        check(self, '--values 1 2 2 4 6 --left 2 --right 5', '1 3 2.6666666666666665')

    def test_case_02(self):
        check(self, '--values 1 2 2 4 --left 2 --right 2', '1 2 2')

    def test_case_03(self):
        check(self, '--values 1 4 --left 2 --right 3', 'EMPTY')


class Task2(unittest.TestCase):

    def test_case_01(self):
        check(self, '--values 1 2 2 4 6 --left 2 --right 5 --open', '3 1 4')

    def test_case_02(self):
        check(self, '--values 1 3 4 5 --left 1 --right 5 --open', '1 2 3.5')


if __name__ == "__main__":
    unittest.main()
