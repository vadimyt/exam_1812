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
        check(self, '--a 1 --b 0 --start -2 --end 2 --step 1', '2 1 2\n0 0 1 2 2\n0 1')

    def test_case_02(self):
        check(self, '--a 1 --b 0 --start -3 --end 2 --step 2', '1 0 2\n0 2 2\n1')


class Task2(unittest.TestCase):

    def test_case_01(self):
        check(self, '--a 1 --b 0 --start -2 --end 2 --step 1 --longest', '2 1 2\n0 0 1 2 2\n0 1\n-2 -1 2')

    def test_case_02(self):
        check(self, '--a 1 --b 0 --start 0 --end 0 --step 1 --longest', '0 1 0\n1\nEMPTY\n0 0 1')


if __name__ == "__main__":
    unittest.main()
