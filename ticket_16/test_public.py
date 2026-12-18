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
            if (i == 0) and value not in ("NONE", "EMPTY"):
                case.assertAlmostEqual(float(actual[j]), float(value), delta=0.000001)
            else:
                case.assertEqual(actual[j], value)


class Task1(unittest.TestCase):

    def test_case_01(self):
        check(self, '--values 2 4 6 8 1 --size 2', '3 7 1\n2 1 3')

    def test_case_02(self):
        check(self, '--values -4 -2 -3 --size 2', '-3 -3\n1 2')


class Task2(unittest.TestCase):

    def test_case_01(self):
        check(self, '--values 2 4 6 8 1 --size 2 --step 1', '3 5 7 4.5\n3 2 4 1')

    def test_case_02(self):
        check(self, '--values 2 4 --size 3 --step 1', 'EMPTY')


if __name__ == "__main__":
    unittest.main()
