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
        check(self, '--values 4 1 3 2 --limit 2', '1 3 4 2\n2\nNO')

    def test_case_02(self):
        check(self, '--values 3 2 1 --limit 0', '3 2 1\n0\nNO')

    def test_case_03(self):
        check(self, '--values 2 2 1 --limit 8', '1 2 2\n2\nYES')


class Task2(unittest.TestCase):

    def test_case_01(self):
        check(self, '--values 4 1 3 2 --limit 2 --report', '1 3 4 2\n2\nNO\n2\n2')

    def test_case_02(self):
        check(self, '--values 1 3 2 --limit 1 --report', '1 2 3\n1\nYES\n2\n2')

    def test_case_03(self):
        check(self, '--values 3 2 1 4 --limit 3 --report', '1 2 3 4\n3\nYES\n4\n3 1')


if __name__ == "__main__":
    unittest.main()
