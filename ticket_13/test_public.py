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
            if (j == 1) and value not in ("NONE", "EMPTY"):
                case.assertAlmostEqual(float(actual[j]), float(value), delta=0.000001)
            else:
                case.assertEqual(actual[j], value)


class Task1(unittest.TestCase):

    def test_case_01(self):
        check(self, '--max 2 --eps 0.12', '4 0.21875')

    def test_case_02(self):
        check(self, '--max 0 --eps 0.1', 'NONE')


class Task2(unittest.TestCase):

    def test_case_01(self):
        check(self, '--max 2 --eps 0.12 0.5 0.1', '4 0.21875 1\n1 0 3\nNONE')

    def test_case_02(self):
        check(self, '--max 1 --eps 0.3 0.4', '2 0.125 1\n1 0 2')


if __name__ == "__main__":
    unittest.main()
