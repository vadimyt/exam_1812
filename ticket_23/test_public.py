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
            if (i == 0 or j == 0) and value not in ("NONE", "EMPTY"):
                case.assertAlmostEqual(float(actual[j]), float(value), delta=0.000001)
            else:
                case.assertEqual(actual[j], value)


class Task1(unittest.TestCase):

    def test_case_01(self):
        check(self, '--terms 3 --size 2 --rank 2', '0.3 0.1\n0.1 2')

    def test_case_02(self):
        check(self, '--terms 3 --size 1 --rank 2', '0.5 -0.2 0.1\n0.2 2')


class Task2(unittest.TestCase):

    def test_case_01(self):
        check(self, '--terms 3 --size 2 --rank 2 --full', '0.3 0.1\nNONE\nEMPTY')

    def test_case_02(self):
        check(self, '--terms 2 --size 2 --rank 1 --full', '0.3\n0.3 1\nEMPTY')

    def test_case_03(self):
        check(self, '--terms 3 --size 1 --rank 2 --full', '0.5 -0.2 0.1\n0.2 2\n2')


if __name__ == "__main__":
    unittest.main()
