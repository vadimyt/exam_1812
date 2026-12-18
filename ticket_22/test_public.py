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
        check(self, '--values 1 3 3 7 --queries 5 8 -2', '3 1\n7 3\n1 0')

    def test_case_02(self):
        check(self, '--values 3 3 --queries 2 4', '3 0\n3 0')


class Task2(unittest.TestCase):

    def test_case_01(self):
        check(self, '--values 1 3 3 7 --queries 5 8 -2 --distance 2', '3 1 2\n7 3 1\nEMPTY')

    def test_case_02(self):
        check(self, '--values 1 3 --queries 1 2 --distance 0', '1 0 1\nEMPTY')


if __name__ == "__main__":
    unittest.main()
