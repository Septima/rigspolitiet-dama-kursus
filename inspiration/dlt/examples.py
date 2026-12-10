"""Filkilder til SQL Server med dlt. Se README.md for opsætning og gennemgang."""

import argparse
import csv
import json
from pathlib import Path
from xml.etree import ElementTree

import dlt
import yaml


MAPPE = Path(__file__).resolve().parent


# 1. Kilden er almindelig Python: én dictionary pr. række.
def laes_csv(fil: Path):
    with fil.open(encoding="utf-8-sig", newline="") as stream:
        laeser = csv.DictReader(stream, delimiter=";")
        if not laeser.fieldnames or len(set(laeser.fieldnames)) != len(laeser.fieldnames):
            raise ValueError(f"{fil}: CSV skal have en header med entydige kolonnenavne")
        for raekke in laeser:
            if None in raekke or any(vaerdi is None for vaerdi in raekke.values()):
                raise ValueError(f"{fil}: forkert antal felter på linje {laeser.line_num}")
            yield raekke


def laes_json(fil: Path):
    with fil.open(encoding="utf-8") as stream:
        data = json.load(stream)
    if not isinstance(data, list) or not all(isinstance(item, dict) for item in data):
        raise ValueError(f"{fil}: JSON skal være en liste af objekter")
    yield from data


def laes_xml(fil: Path):
    # Kun betroede XML-filer: til ukendte filer skal der bruges en sikker XML-parser.
    root = ElementTree.parse(fil).getroot()
    if root.tag != "adresser":
        raise ValueError(f"{fil}: forventede rodelementet <adresser>")
    for element in root:
        if element.tag != "adresse":
            raise ValueError(f"{fil}: forventede <adresse>, fik <{element.tag}>")
        raekke = {}
        for felt in element:
            if felt.tag in raekke or len(felt) or felt.attrib:
                raise ValueError(f"{fil}: ugyldigt eller gentaget felt <{felt.tag}>")
            raekke[felt.tag] = felt.text
        yield raekke


# 2. Dette er en bevidst lille fortolkning af ODCS – ikke en generel validator.
def laes_kontrakt(fil: Path):
    with fil.open(encoding="utf-8") as stream:
        kontrakt = yaml.safe_load(stream)
    if not isinstance(kontrakt, dict) or kontrakt.get("kind") != "DataContract":
        raise ValueError(f"{fil}: forventede en ODCS DataContract")
    objekter = kontrakt.get("schema")
    if not isinstance(objekter, list):
        raise ValueError(f"{fil}: schema skal være en liste")
    adresser = [obj for obj in objekter if isinstance(obj, dict) and obj.get("name") == "adresser"]
    if len(adresser) != 1 or not isinstance(adresser[0].get("properties"), list):
        raise ValueError(f"{fil}: forventede ét schema-objekt med navnet adresser")
    felter = {}
    for egenskab in adresser[0]["properties"]:
        if not isinstance(egenskab, dict):
            raise ValueError(f"{fil}: en property skal være et objekt")
        navn = egenskab.get("name")
        if not isinstance(navn, str) or not navn or navn in felter:
            raise ValueError(f"{fil}: feltnavne skal være entydige og ikke tomme")
        if egenskab.get("logicalType") != "string":
            raise ValueError(f"{fil}: eksemplet understøtter kun logicalType: string")
        required = egenskab.get("required", False)
        if not isinstance(required, bool):
            raise ValueError(f"{fil}: required skal være true eller false")
        felter[navn] = required
    if not felter:
        raise ValueError(f"{fil}: kontrakten skal indeholde mindst ét felt")
    return felter


def kontroller_raekker(raekker, felter):
    for nummer, raekke in enumerate(raekker, start=1):
        if felter is not None:
            ekstra = raekke.keys() - felter.keys()
            if ekstra:
                raise ValueError(f"Række {nummer}: ukendte felter: {sorted(ekstra)}")
            for navn, required in felter.items():
                vaerdi = raekke.get(navn)
                if required and (vaerdi is None or vaerdi == ""):
                    raise ValueError(f"Række {nummer}: {navn} er obligatorisk")
                if vaerdi is not None and not isinstance(vaerdi, str):
                    raise ValueError(f"Række {nummer}: {navn} skal være en tekststreng")
        yield raekke


# 3. En dlt resource forbinder læsningen med en navngiven tabel.
@dlt.resource(name="adresser_csv")
def csv_kilde(fil: Path, felter):
    yield from kontroller_raekker(laes_csv(fil), felter)


@dlt.resource(name="adresser_json")
def json_kilde(fil: Path, felter):
    yield from kontroller_raekker(laes_json(fil), felter)


@dlt.resource(name="adresser_xml")
def xml_kilde(fil: Path, felter):
    yield from kontroller_raekker(laes_xml(fil), felter)


KILDER = {
    "csv": (csv_kilde, MAPPE / "adresser.csv"),
    "json": (json_kilde, MAPPE / "adresser.json"),
    "xml": (xml_kilde, MAPPE / "adresser.xml"),
}


def main():
    parser = argparse.ArgumentParser(description="Læs CSV, JSON eller XML med dlt.")
    parser.add_argument("format", choices=KILDER)
    parser.add_argument("--fil", type=Path, help="Alternativ inputfil")
    parser.add_argument("--kontrakt", type=Path, help="ODCS-kontrakt med adresser-schema")
    handling = parser.add_mutually_exclusive_group(required=True)
    handling.add_argument("--vis", action="store_true", help="Vis rækker uden database")
    handling.add_argument("--indlaes", action="store_true", help="Indlæs i SQL Server")
    parser.add_argument(
        "--skrivemaade", choices=("append", "replace", "merge"), default="append"
    )
    args = parser.parse_args()

    kilde, standardfil = KILDER[args.format]
    felter = laes_kontrakt(args.kontrakt) if args.kontrakt else None
    resource = kilde(args.fil or standardfil, felter)

    if args.vis:
        for raekke in resource:
            print(json.dumps(raekke, ensure_ascii=False))
        return

    # 4. Credentials hentes af dlt fra miljø eller .dlt/secrets.toml.
    pipeline = dlt.pipeline(
        pipeline_name="kursus_filer",
        destination="mssql",
        dataset_name="kursus_dlt",
    )
    info = pipeline.run(resource, write_disposition=args.skrivemaade, primary_key="id")
    print(info)


if __name__ == "__main__":
    main()