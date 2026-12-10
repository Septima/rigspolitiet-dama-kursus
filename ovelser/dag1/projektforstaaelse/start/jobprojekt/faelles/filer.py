import csv
from pathlib import Path


def laes_csv(sti: Path) -> list[dict[str, str]]:
    with sti.open(encoding="utf-8", newline="") as fil:
        laeser = csv.DictReader(fil, delimiter=";")
        if laeser.fieldnames != ["id", "postnummer"]:
            raise ValueError(f"{sti}: forventede kolonnerne id og postnummer")
        raekker = []
        for raekke in laeser:
            id_vaerdi = raekke.get("id")
            postnummer = raekke.get("postnummer")
            if None in raekke or id_vaerdi is None or postnummer is None:
                raise ValueError(f"{sti}: forkert antal felter på linje {laeser.line_num}")
            raekker.append({"id": id_vaerdi, "postnummer": postnummer})
        return raekker
