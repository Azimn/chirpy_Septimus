"""Qualification gate for PR #1; run from repository root.
These assertions intentionally expose inherited defects until repaired.
"""
import unittest
from chirpy.core.regex.templates import SayThatAgainTemplate
from chirpy.core.response_priority import ResponsePriority
import ast
from pathlib import Path


class RepeatQualification(unittest.TestCase):
    def test_direct_and_followup(self):
        template = SayThatAgainTemplate()
        for text in ("could you please repeat yourself", "say that again",
                     "repeat what you just said", "i didn't quite catch that"):
            with self.subTest(text=text):
                self.assertIsNotNone(template.execute(text))

    def test_negative_controls(self):
        template = SayThatAgainTemplate()
        for text in ("don't say that again", "he asked me to say that again",
                     "she said could you repeat yourself", "i like gardening",
                     "please repeat the experiment"):
            with self.subTest(text=text):
                self.assertIsNone(template.execute(text))

    def test_priority_contract(self):
        path = Path(__file__).resolve().parents[1] / "chirpy/response_generators/one_turn_hack/one_turn_hack_response_generator.py"
        tree = ast.parse(path.read_text(encoding="utf-8"))
        method = next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)
                      and n.name == "handle_default_post_checks")
        # A NO candidate cannot beat even the universal fallback.
        self.assertGreater(ResponsePriority.FORCE_START, ResponsePriority.UNIVERSAL_FALLBACK)
        repeat = next(n for n in ast.walk(method) if isinstance(n, ast.If)
                      and any(isinstance(x, ast.Name) and x.id == "say_that_again_slots"
                              for x in ast.walk(n.test)))
        priorities = [n.attr for stmt in repeat.body for n in ast.walk(stmt)
                      if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name)
                      and n.value.id == "ResponsePriority"]
        self.assertIn("FORCE_START", priorities,
                      "Explicit repeat needs an eligible candidate; check actual ranking separately")


if __name__ == "__main__":
    unittest.main()
