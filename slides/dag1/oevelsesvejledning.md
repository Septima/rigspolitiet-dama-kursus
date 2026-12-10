# Øvelsesvejledning – dag 1

**Dag 1 er under opbygning.** Øvelse 1, 4 og 5 kan bruges selvstændigt.
De øvrige øvelser er endnu ikke udarbejdet. Vejledningen hører til
[dagens slides](./slides.md); løsningerne står samlet bagerst.

## Indhold

- [Før I starter](#før-i-starter)
- [Øvelse 1 – Find rundt og genbrug](#øvelse-1--find-rundt-og-genbrug) · 20 min.
- [Øvelse 4 – Kontrollér adresser](#øvelse-4--kontrollér-adresser) · 20 min.
- [Øvelse 5 – Fra terminal til fil](#øvelse-5--fra-terminal-til-fil) · 15 min.
- [Demonstration – log til SQL Server](#demonstration--log-til-sql-server)
- [Opslag: logging](#opslag-logging)
- [Løsninger](#løsninger)

Øvelserne 2, 3 og 6 er reserveret til de øvrige afsnit og udarbejdes senere.

## Før I starter

Arbejd **to og to**, og skift gerne ved tastaturet. Øvelserne 1, 4 og 5 bruger
Python 3.10 eller nyere og standardbiblioteket og kræver ikke dlt eller en database. Åbn kursets
projektmappe i VS Code, vælg en Python-interpreter, og åbn en PowerShell-terminal
i projektets rodmappe. Kontrollér:

```powershell
python --version
```

Underviseren demonstrerer SQL Server-logging, hvis et testmiljø er tilgængeligt.
Det kræver yderligere opsætning; I kan gennemgå koden uden databaseadgang.
For de øvrige dele af dagen afklares kursusmiljø og forudsætninger senere.

## Øvelse 1 – Find rundt og genbrug

**20 minutter · to og to · projektforståelse**

### Formål og baggrund

I skal orientere jer i et lille projekt, følge data gennem modulerne og bruge
en fælles funktion fra to jobs. Det er en forenklet model af et større projekt:
det indlæser hver sin opdigtede CSV-fil og skriver til terminalen, ikke til
dlt eller en database.

Adresse-jobbet bruger allerede funktionen `rens_postnummer` fra det fælles
modul. Leveringsjobbet har derimod sin egen kopi af samme funktion. Jeres
opgave er at finde begge og lade leveringsjobbet bruge den fælles funktion
uden at ændre resultatet.

Funktionen fjerner indledende og afsluttende mellemrum og fylder med nuller
op til mindst fire tegn. Det er rensning, ikke kontrol af om et postnummer
findes eller er gyldigt.

### Sådan gør I

1. Åbn
   [startprojektet](../../ovelser/dag1/projektforstaaelse/start/) i VS Code.
   Find `README.md`, `data/`, `jobprojekt/jobs/`, `jobprojekt/faelles/` og
   `tests/`. Hvad er de forskellige dele til?
2. Åbn en terminal i **startprojektets mappe**, og kør:

   ```powershell
   python -m jobprojekt.jobs.adresse_job
   python -m jobprojekt.jobs.levering_job
   python -m unittest discover -s tests
   ```

   Notér resultatet. Den første kommando skriver `A1: 0800` og `A2: 4200`;
   den anden skriver `L1: 0800` og `L2: 4200`.
3. Åbn `adresse_job.py`. Følg `main()` til filstien i `config.py`, til
   `laes_csv` og til `rens_postnummer`. Brug fx F12 på et funktionsnavn og
   Ctrl+P til at finde en fil. Hvad kommer ind, og hvad vises til sidst?
4. Åbn `levering_job.py`. Find den lokale `rens_postnummer`. Sammenlign den
   med funktionen i `jobprojekt/faelles/postnumre.py`.
5. Fjern den lokale kopi i `levering_job.py`, og importér i stedet den fælles
   funktion. Lad resten af jobbet og den fælles funktion være uændret.
6. Kør begge jobs og testen igen. Kontrollér desuden, at de to jobs bruger
   **samme funktionsobjekt**:

   ```powershell
   python -c "from jobprojekt.jobs import adresse_job, levering_job; print(adresse_job.rens_postnummer is levering_job.rens_postnummer)"
   ```

   Før ændringen er svaret `False`; bagefter skal det være `True`. Importen
   starter ikke jobbene. Sammenlign med løsningen bagerst og drøft, hvordan en
   fremtidig ændring i den fælles funktion kan påvirke begge jobs.

### Hvis I går i stå

- `ModuleNotFoundError`: Kontrollér, at terminalen står i startprojektets mappe,
  og brug `python -m ...` som vist. Vælg også den rigtige Python-interpreter.
- `ImportError`: Stien i importen skal være et modulnavn med punktummer, ikke
  en filsti med skråstreger.
- Funktionen har samme navn to steder: Projektsøgning finder begge, men et
  tekstmatch er ikke nødvendigvis en reference til den samme definition.
- Kører I uden tid: Følg først adresse-jobbet og diskutér importen. Gennemgå
  derefter løsningsforslaget sammen.

### I er færdige, når

- [ ] I kan forklare vejen fra CSV-fil til terminal i adresse-jobbet.
- [ ] Begge jobs bruger den fælles `rens_postnummer`.
- [ ] Begge jobs giver samme resultat som før, testen består, og kontrollen
  af funktionsobjektet viser `True`.
- [ ] I kan forklare, hvad der skal undersøges, før fælles kode ændres.

## Øvelse 4 – Kontrollér adresser

**20 minutter · to og to · datakvalitet**

### Formål og baggrund

I skal omsætte en simpel dataaftale til en dataclass og kontroller, der gør
fejl synlige. Filen indeholder opdigtede adresser. Modellen `Adresse` samler
felterne fra én række. Type hints fortæller, hvilke typer vi forventer, men en
almindelig dataclass kontrollerer ikke typerne automatisk.

En række er gyldig, når alle fire felter er tekst, og:

- `id` er udfyldt og ikke tidligere er set i filen.
- `vejnavn` er udfyldt.
- `postnummer` består af præcis fire cifre fra 0 til 9.

`husnummer` skal være tekst, men må være tomt i dette eksempel. Fjern kun
mellemrum før og efter feltværdierne, når I kontrollerer dem.
Kontrollen af postnummer er kun en formatkontrol – den beviser ikke, at
postnummeret findes. En række med flere fejl tælles kun én gang som ugyldig.
Alle udfyldte id'er regnes som sete, også selv om rækken har andre fejl.

### Sådan gør I

1. Åbn
   [startprojektet](../../ovelser/dag1/datakvalitet/start/kvalitet.py)
   og [datafilen](../../ovelser/dag1/datakvalitet/data/adresser.csv).
   Startkoden indeholder en `Adresse` uden validering, læser CSV-filen og
   tæller dens rækker. `frozen=True` forhindrer almindelig ændring efter
   oprettelsen, men validerer ikke værdierne.
2. Kør fra projektets rodmappe:

   ```powershell
   python ovelser\dag1\datakvalitet\start\kvalitet.py
   ```

3. Tilføj `__post_init__` i `Adresse`. Kontrollér først, at hvert felt er en
   streng; kontrollér derefter id, vejnavn og postnummer efter reglerne.
   Saml eventuelle fejl for rækken, og rejs `ValueError`, hvis der er fejl.
4. Gennemløb filens dictionaries, og opret `Adresse(**raekke)` for hver række.
   Fang modellens `ValueError`, og gem fejlbeskeden. Nummerér datarækker fra 1;
   headeren tælles ikke.
5. Kontrollér id på tværs af rækker med et `set`. Husk også at registrere
   udfyldte id'er fra rækker med andre fejl. Kun en model uden rækkefejl **og**
   med et nyt id kan regnes som gyldig.
6. Vis rækkenummer og fejltype for hver ugyldig række, men ikke hele rækken.
   Gem de godkendte modeller i en liste, og vis antal gyldige og ugyldige
   rækker. Øvelsen indlæser dem ikke i en database.
7. Kør igen, og sammenlign med løsningen bagerst. Diskutér, hvad der skulle
   ske med fejlene, hvis et rigtigt job skulle indlæse data.

### Hvis I går i stå

- `isinstance(self.vejnavn, str)` kontrollerer typen. Kontrollér typen, før
  I bruger `self.vejnavn.strip()` til at se, om feltet er tomt.
- `len(postnummer) == 4`, `postnummer.isascii()` og `postnummer.isdigit()`
  kan tilsammen kontrollere de fire cifre.
- `raise ValueError(", ".join(fejl))` viser de fejl, modellen har fundet.
  Kombinér dem med en eventuel dubletfejl, og tæl rækken kun én gang.
- Har I ikke tid til alle regler, så start med vejnavn og postnummer og
  gennemgå resten af løsningen sammen med underviseren.

### I er færdige, når

- [ ] Hver række forsøges oprettet som en `Adresse` med eksplicit validering.
- [ ] Programmet finder manglende id og vejnavn, dublet og ugyldigt postnummer.
- [ ] Resultatet er **6 rækker, 2 gyldige og 4 ugyldige**.
- [ ] I kan forklare, hvorfor dubletter kontrolleres uden for modellen.

## Øvelse 5 – Fra terminal til fil

**15 minutter · to og to · Python logging**

### Formål og baggrund

Python-modulet `logging` sender hændelser fra en logger til én eller flere
*handlers*. Startkoden sender INFO og højere niveauer til terminalen.
I skal tilføje en fil-handler og afprøve niveauer.

### Sådan gør I

1. Åbn mappen
   [logging](../../ovelser/dag1/logging/), og åbn `start/logging_demo.py`.
   Kør fra projektets rodmappe:

   ```powershell
   cd ovelser\dag1\logging
   python start\logging_demo.py
   ```

2. Tilføj `logging.FileHandler("kursus.log", encoding="utf-8")` til samme logger.
   Tilføj en formatter med tidspunkt, niveau, loggernavn og besked:

   ```python
   logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s")
   ```

3. Log en `debug`, en `warning` og en `error` ud over den eksisterende `info`.
   Brug kun opdigtede og ikke-følsomme beskeder.
4. Kør igen. Åbn `kursus.log` i den aktuelle mappe, og sammenlign med
   terminalen. Hvorfor mangler DEBUG? Skift loggerens niveau til `DEBUG`, og
   prøv igen.
5. Sammenlign med løsningen. Underviseren gennemgår derefter
   databaseeksemplet sammen med holdet.

### Hvis I går i stå

- En handler skal både oprettes, have en formatter og tilføjes med
  `logger.addHandler(...)`.
- `kursus.log` ligger i den mappe, terminalen stod i, da programmet blev kørt.
- Filen tilføjes som standard ved hver kørsel; gamle beskeder bliver stående.

### I er færdige, når

- [ ] INFO, WARNING og ERROR vises i både terminal og fil.
- [ ] DEBUG vises først, når niveauet ændres til DEBUG.
- [ ] I kan forklare forskellen på logger, niveau og handler.

## Demonstration – log til SQL Server

**Fælles demonstration · en del af logging-oplægget.**
Følgende gøres kun mod en aftalt **testdatabase**, aldrig mod produktion.
Uden SQL Server kan I læse koden og drøfte, hvad der ville ske.

1. Underviseren sørger for Microsoft ODBC Driver 17 eller 18 og en bruger med
   adgang til testdatabasen. Opret et virtuelt miljø, og installér `pyodbc`:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   python -m pip install -r requirements.txt
   ```

   Kommandoerne forudsætter, at terminalen står i `ovelser\dag1\logging`.
2. Få en databaseadministrator til at oprette tabellen med
   [kursus_log.sql](../../ovelser/dag1/logging/kursus_log.sql), eller opret den
   selv, hvis det er aftalt. Tabellen skal kun oprettes én gang.
3. Sæt forbindelsen i den aktuelle terminal med organisationens godkendte
   autentifikation og TLS-konfiguration. Eksempel med Windows-autentifikation:

   ```powershell
   $env:DAG1_LOG_DATABASE = "DRIVER={ODBC Driver 18 for SQL Server};SERVER=<server>;DATABASE=<testdatabase>;Trusted_Connection=yes;Encrypt=yes;"
   python database_demo.py
   ```

   Erstat kun pladsholderne med de aftalte oplysninger. Læg aldrig adgangskoder
   i kildekode, Git eller logbeskeder. Serverens certifikat skal kunne valideres;
   spørg administratoren ved forbindelsesproblemer.
4. Gennemgå
   [database_demo.py](../../ovelser/dag1/logging/database_demo.py): handlerens
   `emit` laver et parameteriseret INSERT for hver loghændelse. Den samme
   hændelse sendes også til terminalen.
5. Undersøg resultaterne med et SQL-værktøj:

   ```sql
   SELECT TOP (20) tidspunkt_utc, niveau, besked
   FROM dbo.kursus_log
   ORDER BY tidspunkt_utc DESC;
   ```

Der kommer to nye rækker ved hver gennemført kørsel. Mangler tabellen,
forbindelsen eller rettighederne, fejler demonstrationen eksplicit. Eksemplet
åbner en forbindelse pr. besked for overskuelighed; det er ikke en
produktionsklar løsning med kø, genforsøg eller auditgarantier.

## Opslag: logging

| Begreb | Betydning |
| --- | --- |
| Logger | Modtager beskeder fra koden. |
| Niveau | Angiver alvor og bruges til filtrering: DEBUG, INFO, WARNING, ERROR, CRITICAL. |
| Handler | Sender en hændelse til fx terminal, fil eller en egen databaseintegration. |
| Formatter | Bestemmer tekstens udseende, fx tidspunkt, niveau og besked. |

Både logger og handler kan filtrere på niveau. I eksemplet er loggeren sat til
INFO; derfor kommer DEBUG ikke frem. En handler kan have en strengere grænse.
Log ikke hele rækker, adgangskoder, tokens eller personoplysninger.

## Løsninger

### Løsning til øvelse 1

Et komplet [løsningsprojekt](../../ovelser/dag1/projektforstaaelse/loesning/)
kan køres selvstændigt. Forskellen fra startprojektet er, at
`jobprojekt/jobs/levering_job.py` importerer funktionen:

```python
from jobprojekt.faelles.postnumre import rens_postnummer
```

Den lokale funktion fjernes; kaldet inde i `main()` er uændret.
Adresse-jobbet bruger allerede samme import. I adresse-jobbet er flowet:

```text
data/adresser.csv → faelles.filer.laes_csv → adresse_job.main
                  → faelles.postnumre.rens_postnummer → terminal
```

`config.DATA_MAPPE` leverer stien til data. Begge jobs viser deres to id'er
med postnumrene `0800` og `4200`; `unittest` viser `OK`. Sammenligningen af
funktionsobjekterne giver `True`, når begge imports peger på samme funktion.
`__init__.py`-filerne gør mapperne til almindelige packages. Jobbene ligger
bag `if __name__ == "__main__"`, så import ikke starter dem.

### Løsning til øvelse 4

Det fulde løsningsforslag er
[loesning/kvalitet.py](../../ovelser/dag1/datakvalitet/loesning/kvalitet.py).
Det kan køres fra projektets rodmappe:

```powershell
python ovelser\dag1\datakvalitet\loesning\kvalitet.py
```

For den udleverede fil er resultatet:

```text
Række 3: postnummer skal være fire cifre
Række 4: vejnavn mangler
Række 5: id er gentaget
Række 6: id mangler
Antal rækker: 6
Gyldige: 2; ugyldige: 4
```

`Adresse.__post_init__` kontrollerer felternes typer og værdier og rejser
`ValueError` ved fejl. Selve indlæsningen opretter en model fra hver række og
fanger valideringsfejlen. Et `set` holder styr på id'er på tværs af rækker;
kun modeller uden fejl og dubletter gemmes som godkendte.

Løsningen tæller en række med flere fejl som én ugyldig række. Den kræver
den forventede CSV-header og stopper med en tydelig fejl, hvis en række har
forkert antal felter. Den indlæser og sletter ikke data. Mulige håndteringer i
et rigtigt job er at stoppe, adskille rækker til opfølgning eller fortsætte
efter en aftalt regel. En standard-dataclass læser ikke automatisk en
ODCS-kontrakt; reglerne skal implementeres. Pydantic er et alternativ med mere
indbygget validering, men er ikke nødvendigt for denne øvelse.

### Løsning til øvelse 5

Det fulde løsningsforslag er
[loesning/logging_demo.py](../../ovelser/dag1/logging/loesning/logging_demo.py).
Det tilføjer følgende til den eksisterende terminal-handler:

```python
fil = logging.FileHandler("kursus.log", encoding="utf-8")
fil.setFormatter(
    logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s")
)
logger.addHandler(fil)
```

Kør fra `ovelser\dag1\logging`:

```powershell
python loesning\logging_demo.py
```

Løsningen logger DEBUG, INFO, WARNING og ERROR. DEBUG filtreres fra ved
`logger.setLevel(logging.INFO)`; ændr til `logging.DEBUG` for også at se den.
Filen lukkes og handleren fjernes efter brug. SQL Server-eksemplet bruger en
separat, brugerdefineret handler og er ikke nødvendigt for at løse øvelsen.
