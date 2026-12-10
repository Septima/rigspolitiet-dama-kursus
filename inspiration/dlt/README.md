# dlt: fra filer til SQL Server

Her er en introduktion til Python-biblioteket [dlt](https://dlthub.com/docs/intro),
med små eksempler til undervisningen. Vi læser CSV, JSON eller XML og indlæser
rækkerne i Microsoft SQL Server. Dataene er opdigtede.

## 1. Hvad gør dlt?

Forløbet kan læses som:

```text
fil → Python læser og evt. validerer → dlt resource → dlt pipeline → SQL Server
```

En **resource** er den strøm af data, dlt skal indlæse. En **source** kan samle
flere resources; i dette eksempel kan hver resource bruges direkte. En
**pipeline** styrer indlæsningen til en **destination**. Et **dataset** er her
et databaseschema, som indeholder tabellerne.

Når `pipeline.run(...)` kaldes, udtrækker dlt data, normaliserer dem til tabeller
og indlæser dem. dlt kan udlede kolonner og typer fra data og tilføjer
metadata-kolonner og interne tabeller. Udledte typer er ikke nødvendigvis de
typer, forretningen ønsker: kontrollér dem, især ved datoer, koder og
identifikatorer. dlt gør ikke automatisk data korrekte.

## 2. Installér

Brug et Python-miljø til eksemplerne. I PowerShell fra denne mappe:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install "dlt[mssql]" PyYAML
```

Til selve SQL Server-forbindelsen kræves også **Microsoft ODBC Driver 17 eller
18 for SQL Server**, installeret separat. Se [dlt's SQL Server-vejledning](https://dlthub.com/docs/dlt-ecosystem/destinations/mssql)
og [Microsofts installation af ODBC-driveren](https://learn.microsoft.com/en-us/sql/connect/odbc/download-odbc-driver-for-sql-server).
For at indlæse kræves desuden en eksisterende database, adgang og de nødvendige
rettigheder til schema, tabeller og dlt's metadata. `--vis` kræver ikke en
SQL Server-forbindelse.

## 3. Se filerne uden en database

Kør kommandoerne fra denne mappe:

```powershell
python examples.py csv --vis
python examples.py json --vis
python examples.py xml --vis
```

Alle tre giver de samme to records, fx:

```json
{"id": "1", "vejnavn": "Søndergade", "husnummer": "12", "postnummer": "8000"}
```

`--vis` gennemløber den valgte dlt-resource og viser data. Det er ikke en
databaseindlæsning. Brug `--fil` for at prøve en anden fil med samme struktur:

```powershell
python examples.py csv --vis --fil "C:\data\adresser.csv"
```

CSV-eksemplet forventer UTF-8, semikolon og en header; JSON-eksemplet forventer
en liste af objekter; XML-eksemplet forventer `<adresser>` med `<adresse>` og
simple felter. Tilpas læsefunktionerne til de faktiske data. XML-eksemplet er
kun til **betroede filer**: brug en sikker XML-parser og passende begrænsninger
for størrelse og kompleksitet, hvis filerne kommer fra ukendte afsendere.
JSON indlæses her samlet i hukommelsen. Ved store datamængder bør man vælge
en streaming-læser og tænke over batchstørrelser.

## 4. Følg koden

1. `laes_csv`, `laes_json` og `laes_xml` bruger Python til at omsætte hvert
   format til dictionaries. `yield` afleverer rækkerne én ad gangen til næste
   trin. CSV og XML er tekstbaserede; også postnummeret bevares som tekst,
   så eventuelle foranstillede nuller ikke går tabt.
2. `@dlt.resource(name="adresser_csv")` gør en funktion til en dlt-resource.
   JSON og XML har tilsvarende resources. Navnet bliver som udgangspunkt
   tabelnavnet, så formaterne ikke overskriver hinanden.
3. `dlt.pipeline(pipeline_name="kursus_filer", destination="mssql",
   dataset_name="kursus_dlt")` definerer pipeline, SQL Server-destination og
   databaseschema. Den oprettes først ved `--indlaes`.
4. `pipeline.run(resource, ...)` udfører arbejdet; `info` beskriver resultatet.
   Fejl i læsning, validering og indlæsning får programmet til at fejle.

Filerne læses af **Python-koden**. dlt er ikke i sig selv en universel
CSV-, JSON- eller XML-parser. For eksempelvis mange filer eller cloud storage
findes en [filesystem-source og forskellige readers](https://dlthub.com/docs/dlt-ecosystem/verified-sources/filesystem).
Filesystem-resource alene lister filer; en reader skal læse indholdet.

## 5. Forbind til SQL Server

Opret en lokal `.dlt\secrets.toml` i den mappe, hvor kommandoen køres.
Tilpas felterne til jeres miljø, og gem aldrig filen eller adgangskoder i Git.
Sørg for, at filen er ignoreret af Git, og kontrollér dette med
`git check-ignore .dlt/secrets.toml`:

```toml
[destination.mssql.credentials]
host = "<server>"
port = 1433
database = "<eksisterende database>"
username = "<brugernavn>"
password = "<adgangskode>"
driver = "ODBC Driver 18 for SQL Server"
```

Brug organisationens godkendte metode til credentials og TLS. dlt kan også
læse konfiguration fra miljøvariable; Windows-autentifikation er beskrevet i
[SQL Server-dokumentationen](https://dlthub.com/docs/dlt-ecosystem/destinations/mssql).
Indlæs kun i et aftalt kursus- eller testmiljø:

```powershell
python examples.py csv --indlaes
python examples.py json --indlaes
python examples.py xml --indlaes
```

Se eksempelvis resultatet i SQL Server Management Studio:

```sql
SELECT id, vejnavn, husnummer, postnummer FROM kursus_dlt.adresser_csv;
SELECT id, vejnavn, husnummer, postnummer FROM kursus_dlt.adresser_json;
SELECT id, vejnavn, husnummer, postnummer FROM kursus_dlt.adresser_xml;
```

Tabeller og schema oprettes efter behov, hvis brugeren har rettigheder. Den
faktiske SQL Server-indlæsning forudsætter en konfigureret server; det er ikke
nødvendigt for at afprøve `--vis`.

## 6. Hvad sker der, når jobbet køres igen?

`--skrivemaade` vælger dlt's write disposition:

| Valg | Virkning |
| --- | --- |
| `append` | Standard: tilføj rækker. Samme fil igen giver normalt dubletter. |
| `replace` | Erstat data i den pågældende resource-tabel. Brug kun, når hele indholdet må erstattes. |
| `merge` | Indsæt eller opdatér efter nøgle. Eksemplet bruger `id` som `primary_key`. |

```powershell
python examples.py csv --indlaes --skrivemaade merge
```

Prøv at ændre et vejnavn for et eksisterende `id` i en **kopi** af CSV-filen,
og kør `merge` igen med `--fil`. Vælg en stabil og entydig nøgle i virkelige
data: ved flere rækker med samme nøgle er valget af den beholdte række ikke
nødvendigvis bestemt. `merge` betyder heller ikke, at rækker, som er forsvundet
fra kildefilen, automatisk slettes i destinationen. Se
[merge-dokumentationen](https://dlthub.com/docs/general-usage/merge-loading).

`merge` og inkrementel læsning er ikke det samme: eksemplet læser hele filen
hver gang. dlt kan også holde styr på et cursor-felt eller en ændringsdato, så
kun nye eller ændrede data behandles. Det kræver en pålidelig kilde og omtanke
for forsinkede ændringer, sletninger og genkørsler. dlt gemmer pipeline-state,
schemaer og midlertidige data lokalt og synkroniserer state med destinationen;
beskyt disse data, og hold test- og produktionsmiljøer adskilt. Se
[incremental loading](https://dlthub.com/docs/general-usage/incremental-loading)
og [pipeline](https://dlthub.com/docs/general-usage/pipeline).

## 7. Data contracts: ODCS og dlt er forskellige ting

[Open Data Contract Standard (ODCS)](https://bitol-io.github.io/open-data-contract-standard/latest/)
beskriver en dataaftale i YAML, bl.a. schema, kvalitet, ejerskab og SLA.
[`adresser.odcs.yaml`](adresser.odcs.yaml) er en lille undervisningskontrakt.
Den beskriver et objekt `adresser` med fire tekstfelter.

Prøv kontrakten på alle tre formater:

```powershell
python examples.py csv --vis --kontrakt adresser.odcs.yaml
python examples.py json --vis --kontrakt adresser.odcs.yaml
python examples.py xml --vis --kontrakt adresser.odcs.yaml
```

Koden læser her `schema`, objektets `name`, og felternes `name`, `logicalType`
og `required`. Den accepterer kun teksttyper, afviser ukendte felter og stopper
ved manglende/tomme obligatoriske felter eller værdier, som ikke er tekst.
Fjern for eksempel et `vejnavn` i en kopi af JSON-filen og se fejlen. Den
kontrollerer **ikke** hele ODCS-formatet, versionskompatibilitet, nøglens
entydighed, postnummerets gyldighed, kvalitetsregler, SLA eller øvrige
metadata. `primaryKey` i YAML er dokumentation i dette eksempel; nøglen `id`
angives særskilt i `pipeline.run`. Brug en egentlig ODCS-validator og aftal
en konkret oversættelse af reglerne til validering før produktionsbrug.

dlt's eget [schema contract](https://dlthub.com/docs/general-usage/schema-contracts)
er noget andet: det styrer, hvordan dlt reagerer på schemaændringer, fx nye
kolonner eller inkompatible typer (`evolve`, `freeze` m.fl.). dlt fortolker
ikke automatisk ODCS-filen i dette eksempel. Schema contracts erstatter ikke
forretningsregler eller komplet ODCS-validering.

## 8. Forslag til fælles demonstration

1. Vis de tre filer og kør hvert format med `--vis`. Sammenlign dictionaries.
2. Følg én række fra læsefunktionen via `@dlt.resource` til `pipeline.run`.
3. Indlæs i testdatabasen og undersøg tabeller og dlt's metadata.
4. Kør `append` to gange, og diskutér dubletter. Prøv derefter `merge` med
   en ændret værdi og en stabil nøgle.
5. Aktivér ODCS-eksemplet, og fremprovokér en valideringsfejl. Diskutér,
   hvilke aftaler der endnu ikke håndhæves.

Ved større eller følsomme datasæt skal I desuden aftale logging uden
persondata, adgangsstyring, fejlhåndtering, genkørsel og oprydning i
mellemliggende filer.
