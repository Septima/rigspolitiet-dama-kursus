import logging
import sys


def main():
    logger = logging.getLogger("kursus")
    logger.setLevel(logging.INFO)
    logger.propagate = False

    terminal = logging.StreamHandler(sys.stdout)
    terminal.setFormatter(logging.Formatter("%(levelname)s: %(message)s"))
    logger.addHandler(terminal)

    fil = logging.FileHandler("kursus.log", encoding="utf-8")
    fil.setFormatter(
        logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s")
    )
    logger.addHandler(fil)

    try:
        logger.debug("Tekniske detaljer")
        logger.info("Jobbet starter")
        logger.warning("En række overholder ikke kvalitetsreglerne")
        logger.error("Jobbet kan ikke indlæse data")
    finally:
        logger.removeHandler(fil)
        fil.close()


if __name__ == "__main__":
    main()
