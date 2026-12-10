from jobprojekt.config import DATA_MAPPE
from jobprojekt.faelles.filer import laes_csv


def rens_postnummer(vaerdi: str) -> str:
    return vaerdi.strip().zfill(4)


def main() -> None:
    for raekke in laes_csv(DATA_MAPPE / "leveringer.csv"):
        print(f"{raekke['id']}: {rens_postnummer(raekke['postnummer'])}")


if __name__ == "__main__":
    main()
