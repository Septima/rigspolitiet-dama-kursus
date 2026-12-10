import logging
import sys


def main():
    logger = logging.getLogger("kursus")
    logger.setLevel(logging.INFO)
    logger.propagate = False

    terminal = logging.StreamHandler(sys.stdout)
    terminal.setFormatter(logging.Formatter("%(levelname)s: %(message)s"))
    logger.addHandler(terminal)

    logger.info("Jobbet starter")


if __name__ == "__main__":
    main()
