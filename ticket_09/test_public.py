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
        check(self, '--values 1 9 2 3 4 --fixed 1 --seed 7', '4 9 2 1 3')

    def test_case_02(self):
        check(self, '--values 1 2 --fixed 0 1 --seed 3', '1 2')

    def test_contract(self):
        probe(self, """
import main
a = [1, 9, 2, 3, 4]
result, log = main.shuffle(a, [1], 7)
assert result == [4, 9, 2, 1, 3]
assert result is not a and a == [1, 9, 2, 3, 4]
""")


class Task2(unittest.TestCase):

    def test_case_01(self):
        check(self, '--values 1 9 2 3 4 --fixed 1 --seed 7 --undo', '4 9 2 1 3\n4:3 3:0 2:2\n1 9 2 3 4')

    def test_case_02(self):
        check(self, '--values 8 --seed 1 --undo', '8\nEMPTY\n8')

    def test_contract(self):
        probe(self, """
import main
a = [7, 5, 6]
main.undo(a, [[0, 1], [0, 2]])
assert a == [5, 6, 7]
""")


if __name__ == "__main__":
    unittest.main()
