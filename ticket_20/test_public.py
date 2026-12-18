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
        check(self, '--stock 1 1 2 4 --orders 1 3 4 4', '1 2\n2')

    def test_case_02(self):
        check(self, '--stock 1 1 1 --orders 1', '1 1\n1')


class Task2(unittest.TestCase):

    def test_case_01(self):
        check(self, '--stock 1 1 2 4 --orders 1 3 4 4 --unmatched', '1 2\n2\n3 4\n1 2 3 4')

    def test_case_02(self):
        check(self, '--stock 1 --orders 1 --unmatched', 'EMPTY\n1\nEMPTY\nEMPTY')


if __name__ == "__main__":
    unittest.main()
