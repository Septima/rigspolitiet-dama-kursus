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

    def __post_init__(self):
        fejl = []
        for navn in ("id", "vejnavn", "husnummer", "postnummer"):
            if not isinstance(getattr(self, navn), str):
                fejl.append(f"{navn} skal være tekst")

        if isinstance(self.id, str) and not self.id.strip():
            fejl.append("id mangler")
        if isinstance(self.vejnavn, str) and not self.vejnavn.strip():
            fejl.append("vejnavn mangler")
        if isinstance(self.postnummer, str):
            postnummer = self.postnummer.strip()
            if len(postnummer) != 4 or not postnummer.isascii() or not postnummer.isdigit():
                fejl.append("postnummer skal være fire cifre")

        if fejl:
            raise ValueError(", ".join(fejl))


def main():
    with DATAFIL.open(encoding="utf-8", newline="") as fil:
        laeser = csv.DictReader(fil, delimiter=";")
        if laeser.fieldnames != ["id", "vejnavn", "husnummer", "postnummer"]:
            raise ValueError("CSV skal have den forventede header")
        raekker = list(laeser)

    sete_ider = set()
    gyldige = []
    ugyldige = 0

    for nummer, raekke in enumerate(raekker, start=1):
        if None in raekke or any(vaerdi is None for vaerdi in raekke.values()):
            raise ValueError(f"Række {nummer}: forkert antal felter")

        fejl = []
        identifikator = raekke["id"].strip()
        if identifikator and identifikator in sete_ider:
            fejl.append("id er gentaget")
        if identifikator:
            sete_ider.add(identifikator)

        try:
            adresse = Adresse(**raekke)
        except ValueError as undtagelse:
            fejl.append(str(undtagelse))
        else:
            if not fejl:
                gyldige.append(adresse)

        if fejl:
            ugyldige += 1
            print(f"Række {nummer}: {', '.join(fejl)}")

    print(f"Antal rækker: {len(raekker)}")
    print(f"Gyldige: {len(gyldige)}; ugyldige: {ugyldige}")


if __name__ == "__main__":
    main()
