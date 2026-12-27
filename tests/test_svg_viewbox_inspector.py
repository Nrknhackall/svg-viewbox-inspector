import unittest
from svg_viewbox_inspector import inspect

class SvgTests(unittest.TestCase):
    def test_viewbox_and_units(self):
        result = inspect('<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="50px" viewBox="0 0 200 100"/>')
        self.assertEqual(result["viewBox"]["aspectRatio"], 2)
        self.assertEqual((result["width"], result["height"]), ("100%", "50px"))
    def test_comma_separated_viewbox(self):
        self.assertEqual(inspect('<svg viewBox="-1, 2, 3, 4"/>')["viewBox"]["minX"], -1)
    def test_missing_viewbox(self):
        self.assertFalse(inspect('<svg width="10"/>')["hasViewBox"])
    def test_wrong_root(self):
        with self.assertRaises(ValueError): inspect('<root/>')
    def test_invalid_viewbox_dimensions(self):
        for value in ("1 2 3", "0 0 0 4", "a b c d", "nan 0 1 1", "0 0 inf 1", "0 0 1 -inf"):
            with self.assertRaises(ValueError): inspect(f'<svg viewBox="{value}"/>')

if __name__ == "__main__": unittest.main()
