import unittest
from weather_cli.main import recommendation


class TestRecommendation(unittest.TestCase):
    def test_rainy_cold(self):
        self.assertEqual(recommendation(8, True), "Nimm eine warme, wasserdichte Jacke mit.")

    def test_mild_no_rain(self):
        self.assertEqual(recommendation(12, False), "Eine leichte Jacke reicht.")

    def test_warm(self):
        self.assertEqual(recommendation(24, False), "T-Shirt-Wetter.")


if __name__ == "__main__":
    unittest.main()
