import subprocess
import sys
import unittest


def probe(case, code):
    result = subprocess.run([sys.executable, "-c", code], input="", text=True,
                            capture_output=True, timeout=5)
    case.assertEqual(result.returncode, 0, result.stderr)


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
        check(self, '--values 5 9 -1 8 3 --start 0 --end 5 --step 2', '-1 9 3 8 5')

    def test_case_02(self):
        check(self, '--values 2 1 --start 1 --end 1 --step 1', '2 1')

    def test_contract(self):
        probe(self, """
import main
a = [3, 9, 1]
result = main.arrange(a, 0, 3, 2)
assert result == [1, 9, 3] and a == [3, 9, 1]
assert result is not a and main.arrange(a, 1, 1, 1) is not a
""")


class Task2(unittest.TestCase):

    def test_case_01(self):
        check(self, '--values 5 9 -1 8 3 --start 0 --end 5 --step 2 --keep-negative', '3 9 -1 8 5\n0 4')

    def test_case_02(self):
        check(self, '--values 2 -1 0 --start 0 --end 3 --step 1 --keep-negative', '0 -1 2\n0 2')

    def test_case_03(self):
        check(self, '--values 1 -1 1 --start 0 --end 3 --step 1 --keep-negative', '1 -1 1\nEMPTY')


if __name__ == "__main__":
    unittest.main()
