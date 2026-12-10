import tempfile
import unittest
from pathlib import Path

from jobprojekt.faelles.filer import laes_csv


class CsvTest(unittest.TestCase):
    def test_afviser_forkert_header_eller_raekkelaengde(self):
        eksempler = (
            ("id;andet\nA1;800\n", "forventede kolonnerne"),
            ("id;postnummer\nA1\n", "forkert antal felter"),
        )
        with tempfile.TemporaryDirectory() as mappe:
            fil = Path(mappe) / "data.csv"
            for indhold, besked in eksempler:
                with self.subTest(besked=besked):
                    fil.write_text(indhold, encoding="utf-8")
                    with self.assertRaisesRegex(ValueError, besked):
                        laes_csv(fil)


if __name__ == "__main__":
    unittest.main()
