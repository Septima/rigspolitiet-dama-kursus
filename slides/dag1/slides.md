---
marp: true
paginate: true
style: |

  section::after {
    color: white;
  }
  .columns {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 3rem;

  }

  .center {
    text-align: center;
  }

  .topbar {
  padding-top: 125px;
  }

    .top50 {
  padding-top: 50px;
  }

      .top100 {
  padding-top: 100px;
  }

        .top150 {
  padding-top: 150px;
  }
  img{background-color:transparent}

  header {
        display: grid;
        grid-template-rows: 1fr;
        grid-template-columns: 1fr 1fr;
        grid-gap: 10px;
        box-sizing: border-box;
        justify-content: center;
        width: 100%;
    }

    header img {
        height: 50px;
    }

  footer {
        display: grid;
        grid-template-columns: 1fr max-content;
        #background-color: #bb2e29;
        color: white;
        align-content: right;
        font-size: 20px;
    }

  h1 {
  font-size: 70px;
  color: white;
    }  
  h2 {
  font-size: 50px;
  color: white;
    }

  h3 {
  font-size: 30px;
  color: white;
    }
    
  .slide_heaader {
    position:absolute;top:90px;left:75px;right:75px;font-size:50px;

  }

  li::marker {
  color: #397c67;
    }

   li {
  color: white;
  padding: 0px;
  font-size:30px;
  }

   p {
  color: white;
  padding: 0px;
  padding-top: 30px;
  font-size:30px;
  }

  img[alt~="center"] {
      display: block;
      margin: 0 auto;
    }

      .container {
    display: flex;
  }
  .col {
    flex:1;
    padding-right: 20px;
    padding-left: 20px;
    padding-top: 120px;

  }
    .col_tight {
    flex:1;
    padding-right: 20px;
    padding-left: 20px;
    padding-top: 60px;

  }

  .center_img {
  display: block;
  margin-left: auto;
  margin-right: auto;
  }

  section.code {
  justify-content: flex-start;
  padding-top: 150px;
  }
  section.code p {
  padding-top: 0;
  }
  section.code pre {
  font-size: 25px;
  }

header:  ![Septima](../../ressources/logo/septima.svg "Septima")

footer: Dag 1 – Python, projektforståelse og dlt · udkast





        
---
<!-- backgroundColor: #2e495c -->

<h1 style="position:absolute;top:145px;left:75px;right:75px;font-size:64px;">Python, projektforståelse<br>og dlt</h1>
<h2 style="position:absolute;top:340px;left:75px;right:75px;font-size:45;">Dag 1 · udkast</h2>
<h3 style="position:absolute;top:420px;left:75px;right:75px;font-size:30;">Underviser · dato</h3>

---
<!-- backgroundColor: #397c67 -->

<h1 style="position:absolute;top:80px;left:75px;right:75px;font-size:50px;">Dagens overblik · forslag</h1>

* Introduktion og projektforståelse · 60 min.
* Fra dataaftale til datavarehus · 45 min.
* dlt: pipelines og resources · 50 min.
* Python i den eksisterende arkitektur · 15 min.
* Datakvalitet og logging · 70 min.
* Samlet praktisk case · 90 min.

---
<!-- backgroundColor: #397c67 -->

<h1 style="position:absolute;top:260px;left:75px;right:75px;font-size:60px;">Introduktion</h1>

---
<!-- backgroundColor: #397c67 -->

<h1 style="position:absolute;top:260px;left:75px;right:75px;font-size:60px;">Forstå projektet og dataflowet</h1>

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## Først: få overblik

```text
projekt/
├── README.md          Sådan kører du projektet
├── data/              Eksempeldata
├── jobprojekt/
│   ├── config.py      Stier og indstillinger
│   ├── faelles/       Kode, flere jobs bruger
│   └── jobs/          Selvstændige jobs
└── tests/             Kontrol af adfærd
```

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## Moduler og packages

* Et **modul** er fx `postnumre.py`
* En **package** samler moduler i en mappe
* `__init__.py` gør en mappe til en almindelig package

```python
from jobprojekt.faelles.postnumre import rens_postnummer
```

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## Find et job og kør det

```powershell
python -m jobprojekt.jobs.adresse_job
```

* Kør fra projektmappen
* Følg `main()` og dens imports
* `if __name__ == "__main__":` starter jobbet

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## Navigér i VS Code

* **Explorer:** Få overblik over mapperne
* **Ctrl+P:** Åbn en fil ved navn
* **F12:** Gå til definitionen af en funktion
* **Shift+F12:** Find referencer til funktionen
* **Ctrl+Shift+F:** Søg på tværs af projektet

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## Følg data gennem projektet

```text
data/adresser.csv
       ↓
faelles.filer.laes_csv(...)
       ↓
jobs.adresse_job.main()
       ↓
faelles.postnumre.rens_postnummer(...)
       ↓
terminalen
```

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## Et fælles modul i praksis

```python
# jobprojekt/faelles/postnumre.py
def rens_postnummer(vaerdi: str) -> str:
    return vaerdi.strip().zfill(4)
```

Flere jobs kan importere den samme funktion.

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## Hvad skal være fælles?

* Saml kode med samme ansvar og regler
* Giv funktionen tydelige input og output
* Hold job-specifik logik i det enkelte job
* Undgå, at et import starter et job

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## Før du ændrer fælles kode

* Find alle steder, der bruger modulet
* Forstå, hvad de forventer
* Kør de relevante jobs og tests
* Hold ændringen lille og tydelig

En fælles ændring kan påvirke flere jobs.

---
<!-- _class: code -->
<!-- backgroundColor: #b8063b -->

## Øvelse 1 – Find rundt og genbrug

* **20 min. · to og to**
* Følg dataflowet i adresse-jobbet
* Lad leveringsjobbet bruge det fælles modul
* Kør begge jobs, og kontrollér ændringen

Se øvelse 1 i øvelsesvejledningen.

---
<!-- backgroundColor: #397c67 -->

<h1 style="position:absolute;top:260px;left:75px;right:75px;font-size:60px;">Fra dataaftale til datavarehus</h1>

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## Følg dataflowet

```text
Dataaftale / eventuel datakontrakt
              ↓
Filkilde: CSV, JSON eller XML
              ↓
Læsning og eventuel validering
              ↓
dlt resource og pipeline
              ↓
SQL Server → datavarehus
```

---
<!-- backgroundColor: #397c67 -->

<h1 style="position:absolute;top:260px;left:75px;right:75px;font-size:60px;">CSV, JSON og XML som kilder</h1>

---
<!-- backgroundColor: #397c67 -->

<h1 style="position:absolute;top:260px;left:75px;right:75px;font-size:60px;">dlt: resources og pipelines</h1>

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## Hvad gør dlt?

```text
Python-data → extract → normalize → load → destination
```

* **Extract:** Hent data fra resources
* **Normalize:** Forbered tabeller og schema
* **Load:** Skriv data til destinationen

Python-koden læser stadig filen.

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## De vigtigste begreber

* **Resource:** leverer data, fx adresser fra en fil
* **Source:** samler en eller flere resources
* **Pipeline:** styrer forløbet til destinationen
* **Destination:** fx SQL Server
* **Dataset:** en gruppe tabeller, her et databaseschema

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## En resource læser en fil

```python
from pathlib import Path
import dlt
from examples import laes_csv

@dlt.resource(name="adresser_csv")
def adresser(fil: Path):
    yield from laes_csv(fil)
```

`laes_csv` er læsefunktionen i kursuseksemplet.

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## Se data uden en database

```python
# Fortsættelse af forrige eksempel
for raekke in adresser(Path("adresser.csv")):
    print(raekke)
```

* Kør fra mappen `inspiration/dlt`
* Én dictionary repræsenterer her én række
* Ingen pipeline eller database er nødvendig

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## En source samler resources

```python
import dlt
from examples import MAPPE, csv_kilde, json_kilde

@dlt.source
def adressekilder():
    return (
        csv_kilde(MAPPE / "adresser.csv", None),
        json_kilde(MAPPE / "adresser.json", None),
    )
```

En source er valgfri, når én resource er nok.

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## Opret en pipeline

```python
import dlt
from examples import MAPPE, csv_kilde

pipeline = dlt.pipeline(
    pipeline_name="kursus_filer",
    destination="mssql",
    dataset_name="kursus_dlt",
)
```

Her er `kursus_dlt` SQL Server-schemaet.

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## Kør pipelinen

```python
# Fortsættelse af forrige eksempel
info = pipeline.run(
    csv_kilde(MAPPE / "adresser.csv", None),
)
print(info)
```

* `run` udfører extract, normalize og load
* En source kan også gives til `run`
* Indlæs kun i et aftalt testmiljø

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## Schema og tabeller

* dlt udleder som udgangspunkt kolonner og typer
* Resource-navnet bliver normalt tabelnavnet
* Indlejrede data kan give flere tabeller
* dlt tilføjer metadata til indlæsningen

Kontrollér typer og schema – udledt er ikke altid korrekt.

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## Hvad sker der ved genkørsel?

* **append:** tilføjer rækker; samme fil kan give dubletter
* **replace:** erstatter data i tabellen
* **merge:** sammenfletter ud fra aftalte nøgler

```python
pipeline.run(resource, write_disposition="merge", primary_key="id")
```

Vælg en stabil nøgle og en aftalt strategi.

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## State og inkrementel læsning

* dlt gemmer state og schema mellem kørsler
* En cursor kan bruges til at læse nye ændringer
* `merge` og inkrementel læsning er ikke det samme
* Planlæg genkørsel, forsinkede ændringer og sletninger

Vores fileksempel læser hele filen hver gang.

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## Forbindelse og sikkerhed

* Installér `dlt[mssql]` og en SQL Server ODBC-driver
* Brug aftalt konfiguration til forbindelsen
* Hold adgangskoder ude af kode og Git
* Aftal database, rettigheder og TLS

Læsning med `--vis` kræver ikke en database.

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## Prøv de tre filkilder

```powershell
cd inspiration\dlt
python examples.py csv --vis
python examples.py json --vis
python examples.py xml --vis
```

Følg derefter én række fra læser til resource og pipeline.

---
<!-- backgroundColor: #397c67 -->

<h1 style="position:absolute;top:230px;left:75px;right:75px;font-size:60px;">Python i den eksisterende arkitektur</h1>

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## Hvor passer ændringen ind?

* Find jobbets entry point og eksisterende dataflow
* Genbrug projektets moduler og konfiguration
* Respektér aftaler om input, output og fejl
* Undersøg, hvem der afvikler jobbet

Tilpas løsningen til projektet – ikke omvendt.

---
<!-- backgroundColor: #397c67 -->

<h1 style="position:absolute;top:260px;left:75px;right:75px;font-size:60px;">Datakvalitet</h1>

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## Hvad er datakvalitet?

Data skal kunne bruges til det aftalte formål.

* **Fuldstændighed:** Er obligatoriske felter udfyldt?
* **Gyldighed:** Har værdierne det forventede format?
* **Entydighed:** Forekommer en nøgle kun én gang?

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## Fra aftale til kontrol

* `vejnavn` skal være udfyldt
* `postnummer` skal være fire cifre
* `id` skal være udfyldt og entydigt

En kontrakt beskriver aftalen. Kode skal kontrollere den.

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## Én række bliver til en dataclass

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Adresse:
    id: str
    vejnavn: str
    husnummer: str
    postnummer: str
```

En model giver struktur – men type hints validerer ikke data.

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## Kontrollér, når modellen oprettes

```python
# Et eksempel på en regel i Adresse
def __post_init__(self):
    if not isinstance(self.vejnavn, str):
        raise ValueError("vejnavn skal være tekst")
    if not self.vejnavn.strip():
        raise ValueError("vejnavn mangler")
```

Tilføj også regler for id og postnummer.

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## Fra filrække til model

```python
# raekke er en dictionary fra CSV, JSON eller XML
try:
    adresse = Adresse(**raekke)
except ValueError as fejl:
    print(f"Række {nr}: {fejl}")
```

Kontrollér også regler **på tværs af rækker** – fx dubletter.

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## Hvad gør vi ved fejl?

* Stop hele indlæsningen
* Afvis eller adskil ugyldige rækker
* Fortsæt med en tydelig advarsel

Valget afhænger af aftalen og konsekvensen.

---
<!-- _class: code -->
<!-- backgroundColor: #b8063b -->

## Øvelse 4 – Kontrollér adresser

* **20 min. · to og to**
* Opret og kontrollér en dataclass for hver række
* Find ugyldige værdier og dubletter
* Optæl gyldige og ugyldige rækker
* Sammenlign med løsningen

Se øvelse 4 i øvelsesvejledningen.

---
<!-- backgroundColor: #397c67 -->

<h1 style="position:absolute;top:260px;left:75px;right:75px;font-size:60px;">Logging og afvikling</h1>

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## Hvorfor logge?

* Hvad skete der under kørslen?
* Hvor opstod fejlen?
* Hvad skal en kollega undersøge?

Log hændelser – ikke følsomme data.

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## Vælg et niveau

* **DEBUG:** detaljer til fejlsøgning
* **INFO:** normale hændelser
* **WARNING:** noget uventet
* **ERROR:** en operation fejlede
* **CRITICAL:** en alvorlig fejl

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## En enkel logger: basicConfig

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s",
)
logger = logging.getLogger("kursus")
logger.info("Jobbet starter")
logger.warning("2 rækker afvist")
```

```text
INFO: Jobbet starter
WARNING: 2 rækker afvist
```

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## Hvad sker der med en logbesked?

`logger.warning("2 rækker afvist")`

**Logger** → **LogRecord** → **handler** → destination

* Loggeren kontrollerer niveauet
* En handler vælger destination og kan formatere beskeden
* Flere handlers kan modtage den samme LogRecord

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## Opsæt en handler selv

```python
import logging

logger = logging.getLogger("kursus")
logger.setLevel(logging.INFO)
logger.propagate = False

terminal = logging.StreamHandler()
terminal.setFormatter(logging.Formatter(
    "%(levelname)s: %(message)s"))
logger.addHandler(terminal)
logger.info("Jobbet starter")
```

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## Tilføj en fil

```python
# Fortsættelse af opsætningen på forrige slide
fil = logging.FileHandler("kursus.log", encoding="utf-8")
fil.setFormatter(logging.Formatter(
    "%(asctime)s %(levelname)s: %(message)s"))
logger.addHandler(fil)

logger.info("Jobbet starter")
```

Samme hændelse går nu til **terminal og fil**.

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## Forskellige niveauer pr. handler

```python
# Fortsættelse: loggeren er sat til INFO
terminal.setLevel(logging.WARNING)
fil.setLevel(logging.INFO)

logger.info("Jobbet starter")
logger.warning("2 rækker afvist")
```

* Terminal: WARNING
* Fil: INFO og WARNING

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## Bag kulissen: en handler

```python
import logging

class VisHandler(logging.Handler):
    def emit(self, record):
        print(f"{record.levelname}: {record.getMessage()}")

logger = logging.getLogger("demo.handler")
logger.setLevel(logging.INFO)
logger.propagate = False
logger.addHandler(VisHandler())
logger.warning("2 rækker afvist")
```

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## Log til SQL Server

* Python har ikke en indbygget SQL Server-handler
* En brugerdefineret handler kan skrive til en tabel
* Forbindelse, rettigheder og fejl skal håndteres
* Alternativ: lad platformen opsamle terminal- eller fillog

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## SQL Server: hvad gør emit?

```python
# Uddrag af SqlServerHandler.emit
with closing(pyodbc.connect(self.connection_string)) as forbindelse:
    forbindelse.cursor().execute(
        "INSERT INTO dbo.kursus_log "
        "(tidspunkt_utc, niveau, besked) VALUES (?, ?, ?)",
        tidspunkt, record.levelname, record.getMessage(),
    )
    forbindelse.commit()
```

En handler kan omsætte en **LogRecord** til en databaserække.

---
<!-- _class: code -->
<!-- backgroundColor: #2e495c -->

## Log nyttigt – og sikkert

* Log antal og type af fejl frem for hele datarækker
* Log ikke adgangskoder, tokens eller personoplysninger
* Aftal adgang, opbevaringstid og logniveau

---
<!-- _class: code -->
<!-- backgroundColor: #b8063b -->

## Øvelse 5 – Fra terminal til fil

* **15 min. · to og to**
* Tilføj en fil-handler og log på flere niveauer
* Kør igen, og sammenlign terminal og fil
* Se SQL Server-demonstrationen sammen

Se øvelse 5 i øvelsesvejledningen.

---
<!-- backgroundColor: #397c67 -->

<h1 style="position:absolute;top:260px;left:75px;right:75px;font-size:60px;">Samlet praktisk case</h1>

---
<!-- backgroundColor: #397c67 -->

<h1 style="position:absolute;top:200px;left:75px;right:75px;font-size:60px;">Opsamling og næste skridt</h1>