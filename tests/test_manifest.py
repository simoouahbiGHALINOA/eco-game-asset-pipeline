import unittest

from eco_game_asset_pipeline import Asset, validate_assets


class ValidateAssetsTests(unittest.TestCase):
    def test_accepts_supported_relative_assets(self) -> None:
        assets = [Asset("hero", "assets/hero.glb", "model")]
        self.assertEqual(validate_assets(assets), assets)

    def test_rejects_unsafe_paths(self) -> None:
        with self.assertRaisesRegex(ValueError, "stay within"):
            validate_assets([Asset("hero", "../hero.glb", "model")])
        with self.assertRaisesRegex(ValueError, "portable separators"):
            validate_assets([Asset("hero", "assets\\hero.glb", "model")])

    def test_rejects_duplicate_ids_and_unknown_types(self) -> None:
        duplicate = [Asset("same", "a.png", "texture"), Asset("same", "b.png", "texture")]
        with self.assertRaisesRegex(ValueError, "duplicate"):
            validate_assets(duplicate)
        with self.assertRaisesRegex(ValueError, "unsupported"):
            validate_assets([Asset("font", "font.ttf", "font")])


if __name__ == "__main__":
    unittest.main()
