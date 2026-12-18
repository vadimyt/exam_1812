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
        check(self, '--values 3 2 1 --weight 2', 'selection 3 1 5\nbubble 3 3 9\nselection')

    def test_case_02(self):
        check(self, '--values 2 1 --weight 1', 'selection 1 1 2\nbubble 1 1 2\nTIE')


class Task2(unittest.TestCase):

    def test_case_01(self):
        check(self, '--values 3 2 1 --weight 2 --max-weight 3', 'selection 3 1 5\nbubble 3 3 9\nselection\n1')

    def test_case_02(self):
        check(self, '--values 1 2 3 4 --weight 3 --max-weight 5', 'selection 6 0 6\nbubble 3 0 3\nbubble\nNONE')


if __name__ == "__main__":
    unittest.main()
