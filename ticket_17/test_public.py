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
        check(self, '--values 4 0 2 4 --center 2 --count 3', '2 0 1')

    def test_case_02(self):
        check(self, '--values 2 -1 1 --count 2', '1 2')


class Task2(unittest.TestCase):

    def test_case_01(self):
        check(self, '--values 4 0 2 4 --center 2 --count 3 --by-value', '2 1 0\n3')

    def test_case_02(self):
        check(self, '--values 2 -1 1 --count 3 --by-value', '1 2 0\nEMPTY')

    def test_case_03(self):
        check(self, '--values 1 -1 1 --count 1 --by-value', '1\n0 2')


if __name__ == "__main__":
    unittest.main()
