import csv
from dataclasses import dataclass
from pathlib import Path


DATAFIL = Path(__file__).resolve().parent.parent / "data" / "adresser.csv"


@dataclass(frozen=True)
class Adresse:
    id: str
    vejnavn: str
    husnummer: str
    postnummer: str

    # Tilføj __post_init__ og reglerne for én række her.


def main():
    with DATAFIL.open(encoding="utf-8", newline="") as fil:
        raekker = list(csv.DictReader(fil, delimiter=";"))

    print(f"Antal rækker: {len(raekker)}")
    # Tilføj kontrollen her. CSV-headeren er ikke en datarække.


if __name__ == "__main__":
    main()
