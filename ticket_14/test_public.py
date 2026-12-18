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
        check(self, '--values -2 1 -2 3 --queries 1 0', '2 1\n2 0')

    def test_case_02(self):
        check(self, '--values 4 4 --queries 3 4 5', '0 0\n0 2\n2 0')


class Task2(unittest.TestCase):

    def test_case_01(self):
        check(self, '--values -2 1 -2 3 --queries 1 0 --rank 3', '2 1\n2 0\n1')

    def test_case_02(self):
        check(self, '--values 3 1 1 --queries 1 --rank 2', '0 2\n1')


if __name__ == "__main__":
    unittest.main()
