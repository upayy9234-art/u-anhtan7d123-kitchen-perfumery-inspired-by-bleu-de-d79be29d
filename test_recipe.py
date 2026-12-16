"""Stdlib-only checks for the recipe entry. Run: python3 -m unittest"""

import unittest

import main


class RecipeTest(unittest.TestCase):
    def test_gate_length(self):
        text = main.validate(main.recipe_text())
        self.assertTrue(1 <= len(text) <= 800)
        self.assertTrue(text.strip())

    def test_weights_add_up(self):
        oils = sum(g for _, g in main.TOP + main.HEART + main.BASE)
        self.assertAlmostEqual(oils, 5.4)
        self.assertAlmostEqual(oils + main.ALCOHOL_G, 30.0)
        self.assertIn("Total 30.0 g.", main.recipe_text())

    def test_pyramid_balance(self):
        top = sum(g for _, g in main.TOP)
        heart = sum(g for _, g in main.HEART)
        base = sum(g for _, g in main.BASE)
        self.assertLess(top, heart)
        self.assertLess(heart, base)

    def test_all_public_notes_present(self):
        text = main.recipe_text().lower()
        for note in main.PUBLIC_NOTES:
            self.assertIn(note, text)

    def test_ends_with_patch_test(self):
        lines = main.recipe_text().splitlines()
        self.assertTrue(lines[-1].startswith("Patch test:"))
        self.assertIn("inner arm", lines[-1])
        self.assertIn("24 hours", lines[-1])

    def test_maceration_and_storage(self):
        text = main.recipe_text().lower()
        self.assertIn("14 days", text)
        self.assertIn("cool and dark", text)
        self.assertIn("away from heat and flame", text)


if __name__ == "__main__":
    unittest.main()
