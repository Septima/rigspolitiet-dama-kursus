import unittest

from jobprojekt.faelles.postnumre import rens_postnummer


class PostnummerTest(unittest.TestCase):
    def test_rens_postnummer(self):
        self.assertEqual(rens_postnummer(" 800"), "0800")
        self.assertEqual(rens_postnummer("4200 "), "4200")


if __name__ == "__main__":
    unittest.main()
