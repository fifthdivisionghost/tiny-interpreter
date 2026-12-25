import os
import unittest

import interpreter
from interpreter import TinyRuntimeError, TinySyntaxError, run

HERE = os.path.dirname(os.path.abspath(__file__))


class InterpreterTests(unittest.TestCase):
    def test_sample_program(self):
        with open(os.path.join(HERE, "factorial.tiny")) as file:
            output, memory = run(file.read())
        self.assertEqual(output[-1], "5 120")
        self.assertEqual(memory, {"n": 6, "total": 120})

    def test_arithmetic(self):
        source = "set a 7\nset b a\nsub b 10\nmul b -2\ndiv a 2\nprint a b"
        self.assertEqual(run(source)[0], ["3 6"])

    def test_goto_and_comparisons(self):
        self.assertEqual(run("goto end\nprint 1\nlabel end\nprint 2")[0], ["2"])
        self.assertEqual(run("if 2 > 1 goto x\nprint 1\nlabel x")[0], [])
        self.assertEqual(run("if 2 == 1 goto x\nprint 1\nlabel x")[0], ["1"])

    def test_syntax_errors(self):
        for source in ("jump 3", "set x", "set 9 1", "goto nowhere", "print",
                       "if 1 != 2 goto a\nlabel a", "label a\nlabel a"):
            with self.subTest(source=source), self.assertRaises(TinySyntaxError):
                run(source)

    def test_runtime_errors(self):
        for source in ("print x", "set x 1\ndiv x 0", "label a\ngoto a"):
            with self.subTest(source=source), self.assertRaises(TinyRuntimeError):
                run(source)

    def test_errors_name_the_line(self):
        with self.assertRaisesRegex(TinyRuntimeError, "line 3"):
            run("# note\nset x 1\nprint y")

    def test_numbers(self):
        self.assertTrue(interpreter.is_number("-12"))
        for text in ("--1", "1-", "-", "a"):
            with self.subTest(text=text):
                self.assertFalse(interpreter.is_number(text))


if __name__ == "__main__":
    unittest.main()
