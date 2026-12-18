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
        check(self, '--values 3 1 -3 2 --threshold 3 --rank 2', '0 3\n3 3\n3')

    def test_case_02(self):
        check(self, '--values 2 2 2 --threshold 2 --rank 2', '0\n2\nNONE')


class Task2(unittest.TestCase):

    def test_case_01(self):
        check(self, '--values 3 1 -3 2 --threshold 3 --rank 2 --indices', '0 3\n3 3\n3\n0 3')

    def test_case_02(self):
        check(self, '--values 0 --threshold 1 --rank 1 --indices', 'EMPTY\nEMPTY\nNONE\nEMPTY')

    def test_case_03(self):
        check(self, '--values 2 -2 5 --threshold 2 --rank 1 --indices', '0 2\n2 5\n5\n2')


if __name__ == "__main__":
    unittest.main()
