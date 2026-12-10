import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from ovelser.dag1.datakvalitet.loesning import kvalitet


class AdresseTest(unittest.TestCase):
    def test_gyldig_model_bevarer_postnummer_som_tekst(self):
        adresse = kvalitet.Adresse("1", "Torvet", "2", "0800")
        self.assertEqual(adresse.postnummer, "0800")

    def test_ugyldige_vaerdier_afvises_ved_oprettelse(self):
        for felt, vaerdi, besked in (
            ("id", "", "id mangler"),
            ("vejnavn", " ", "vejnavn mangler"),
            ("husnummer", None, "husnummer skal være tekst"),
            ("postnummer", 8000, "postnummer skal være tekst"),
            ("postnummer", "80a0", "postnummer skal være fire cifre"),
        ):
            with self.subTest(felt=felt, vaerdi=vaerdi):
                data = {"id": "1", "vejnavn": "Torvet", "husnummer": "2", "postnummer": "8000"}
                data[felt] = vaerdi
                with self.assertRaisesRegex(ValueError, besked):
                    kvalitet.Adresse(**data)

    def test_ugyldig_raekkes_id_regnes_som_set_og_fejl_taelles_en_gang(self):
        with tempfile.TemporaryDirectory() as mappe:
            fil = Path(mappe) / "adresser.csv"
            fil.write_text(
                "id;vejnavn;husnummer;postnummer\n"
                "1;;2;80a0\n"
                "1;Torvet;2;8000\n",
                encoding="utf-8",
            )
            output = io.StringIO()
            with patch.object(kvalitet, "DATAFIL", fil), contextlib.redirect_stdout(output):
                kvalitet.main()

        self.assertIn("Række 1: vejnavn mangler, postnummer skal være fire cifre", output.getvalue())
        self.assertIn("Række 2: id er gentaget", output.getvalue())
        self.assertIn("Gyldige: 0; ugyldige: 2", output.getvalue())

    def test_fejlagtig_csv_struktur_stopper_med_forklaring(self):
        eksempler = (
            ("id;vejnavn\n1;Torvet\n", "forventede header"),
            ("id;vejnavn;husnummer;postnummer\n1;Torvet\n", "forkert antal felter"),
        )
        with tempfile.TemporaryDirectory() as mappe:
            fil = Path(mappe) / "adresser.csv"
            for indhold, besked in eksempler:
                with self.subTest(besked=besked):
                    fil.write_text(indhold, encoding="utf-8")
                    with patch.object(kvalitet, "DATAFIL", fil):
                        with self.assertRaisesRegex(ValueError, besked):
                            kvalitet.main()


if __name__ == "__main__":
    unittest.main()
