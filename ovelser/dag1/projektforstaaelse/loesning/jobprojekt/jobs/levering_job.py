from jobprojekt.config import DATA_MAPPE
from jobprojekt.faelles.filer import laes_csv
from jobprojekt.faelles.postnumre import rens_postnummer


def main() -> None:
    for raekke in laes_csv(DATA_MAPPE / "leveringer.csv"):
        print(f"{raekke['id']}: {rens_postnummer(raekke['postnummer'])}")


if __name__ == "__main__":
    main()
