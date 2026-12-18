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
        for j, value in enumerate(target):
            if (i == 1) and value not in ("NONE", "EMPTY"):
                case.assertAlmostEqual(float(actual[j]), float(value), delta=0.000001)
            else:
                case.assertEqual(actual[j], value)


class Task1(unittest.TestCase):

    def test_case_01(self):
        check(self, '', '-1 5\n2\n1', '5\nabc\n-1\nstop\n8\n')

    def test_case_02(self):
        check(self, '', 'EMPTY\nEMPTY\n1', ' \nfoo\nstop\n')

    def test_case_03(self):
        check(self, '', '1 2\n1.5\n0', '1\n2\nstop\n')


class Task2(unittest.TestCase):

    def test_case_01(self):
        check(self, '--limit 2', '-1 5\n2\n1\nLIMIT', '5\nabc\n-1\nstop\n8\n')

    def test_case_02(self):
        check(self, '--limit 3', '0\n0\n0\nEOF', '0\n')


if __name__ == "__main__":
    unittest.main()
