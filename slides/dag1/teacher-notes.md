# Lærernoter – dag 1

**Dag 1 er under opbygning.** Projektforståelse, datakvalitet og logging har
selvstændige øvelser; dlt har en generel introduktion og demonstration. De
øvrige afsnit er stadig skitser. Noterne følger rækkefølgen i
[slidesene](./slides.md). Den tilhørende
[øvelsesvejledning](./oevelsesvejledning.md) og
[øvelsesmappen](../../ovelser/dag1/README.md) er også kladder.

Tidsfordelingen er et forslag på 330 minutter aktiv undervisning og øvelser,
eksklusive pauser og frokost. Opsamlingen indgår i den samlede case. De øvrige
øvelser, forudsætninger og løsninger skal udvikles, før hele dagen kan afholdes.

## Slide 1 – Python, projektforståelse og dlt

Byd velkommen. Dagen skal hjælpe deltagerne med at forstå og ændre Python-kode,
der læser data og afleverer dem til en database. Udfyld underviser og dato.

## Slide 2 – Dagens overblik

Gennemgå forslaget: projektforståelse, dataaftale og dataflow, dlt, tilpasning
til den eksisterende arkitektur, datakvalitet og logging og til sidst en samlet
case. Tidspunkter og øvelser skal fastlægges sammen med de konkrete materialer.

## Slide 3 – Introduktion

**Forslag: 20 minutter.** Afstem deltagernes Python-erfaring og vis den
overordnede vej fra kilde til SQL Server. Etablér forbindelsen til dag 2, hvor
kodekvalitet, tests, debugging og Git behandles mere indgående.

## Slide 4 – Forstå projektet og dataflowet

**40 minutter: ca. 20 minutters oplæg og demonstration og 20 minutters
øvelse.** Brug det lille
[startprojekt](../../ovelser/dag1/projektforstaaelse/start/). Det forestiller
to eksisterende jobs, men kræver hverken dlt eller en database. Vis, hvordan
man finder entry point, konfiguration, fælles moduler og data. Eksemplet er en
model for navigation, ikke en påstand om deltagernes faktiske arkitektur.

**Forberedelse:** Åbn startprojektets mappe i VS Code, vælg en Python-interpreter
og kontrollér, at begge jobs og testen kan køres fra projektmappen. Gennemgå
eventuelt startprojektets README. Efter øvelsen sammenlignes med
[løsningsprojektet](../../ovelser/dag1/projektforstaaelse/loesning/).

## Slide 5 – Først: få overblik

Vis den faktiske mappestruktur og forklar ansvarsfordelingen: README beskriver
startkommandoer, `data` indeholder opdigtede filer, `config.py` angiver
datamappen, `faelles` rummer genbrugelig kode, `jobs` samler de enkelte jobs,
og `tests` kontrollerer et udvalgt eksempel. Store projekter kan også have
`pyproject.toml`, miljøkonfiguration og flere integrationspakker. Der findes
ikke én korrekt mappestruktur; følg projektets egne konventioner.

**Mulige spørgsmål**

- *Skal alle projekter have disse mapper?* – Nej. Strukturen er et eksempel;
  størrelsen og ansvaret i det konkrete projekt afgør opdelingen.
- *Hvor begynder jeg i et ukendt projekt?* – Læs README og projektets opsætning,
  find et konkret entry point, og følg én brugssituation derfra.

## Slide 6 – Moduler og packages

Et modul er her en Python-fil, fx `postnumre.py`. `faelles` og `jobprojekt`
er packages, som indeholder moduler og andre packages. Læs importen fra venstre
mod højre: `jobprojekt` → `faelles` → `postnumre` → `rens_postnummer`.
Eksemplet har en tom `__init__.py` i hver package. Python understøtter også
namespace-packages uden `__init__.py`; den fil er derfor ikke altid påkrævet.

**Mulige spørgsmål**

- *Hvad sker der ved import?* – Python indlæser modulet, hvis det ikke allerede
  er indlæst i processen, og udfører dets kode på modulniveau.
- *Skal `__init__.py` indeholde kode?* – Nej, den kan være tom. Hvis den
  indeholder kode, bliver den også udført, når pakken importeres.

## Slide 7 – Find et job og kør det

Åbn `jobprojekt/jobs/adresse_job.py`. Kør kommandoen fra **startprojektets
rodmappe**, så Python kan finde pakken. `-m` angiver et modulnavn, ikke en filsti.
Følg imports og derefter `main()`. `if __name__ == "__main__"` gør, at selve
jobbet kun startes, når modulet køres som entry point – ikke bare ved import.

**Mulige spørgsmål**

- *Hvorfor kan jeg ikke altid køre filen direkte med dens sti?* – Søgestien
  og pakkekonteksten kan være anderledes. Følg projektets dokumenterede
  kommando og valgte Python-miljø.
- *Skal alle jobs have en `main`?* – Nej, et framework kan have andre entry
  points. Det vigtige er at finde, hvad der faktisk starter jobbet.

## Slide 8 – Navigér i VS Code

Demonstrér fra `adresse_job.py`: åbn `postnumre.py` med Ctrl+P, gå fra
`rens_postnummer` til definitionen med F12, og find referencer med Shift+F12.
Brug projektsøgning til at opdage den lokale dublet i `levering_job.py`.
Symbolnavigation afhænger af, at den rigtige Python-interpreter er valgt, og at
VS Code kan analysere projektet. Søgning efter tekst er et nyttigt supplement.

**Mulige spørgsmål**

- *Er alle tekstmatch kald til samme funktion?* – Nej. Et ens navn kan være en
  anden definition; brug definition og referencer til at skelne.
- *Hvad hvis F12 ikke virker?* – Kontrollér Python-udvidelsen, interpreter og
  projektmappe; åbn ellers filen og følg importen manuelt.

## Slide 9 – Følg data gennem projektet

Følg adresse-jobbet: `config.DATA_MAPPE` peger på projektets datamappe,
`laes_csv` læser `adresser.csv`, og `main()` sender hver rækkes postnummer til
den fælles funktion, før resultatet vises. Dette eksempel skriver til terminalen
og hverken til SQL Server eller gennem dlt.

**Mulige spørgsmål**

- *Hvorfor ligger stien i config?* – Jobbet skal kunne finde data uden at
  gentage en hårdkodet sti flere steder. Her er stien baseret på filens placering.
- *Er læseren generel til alle CSV-filer?* – Nej. Den forventer netop
  kolonnerne `id` og `postnummer`; andre formater kræver tilpasning.

## Slide 10 – Et fælles modul i praksis

Åbn `jobprojekt/faelles/postnumre.py`. Funktionen tager tekst ind og returnerer
tekst. Den fjerner mellemrum omkring værdien og fylder med nuller op til mindst
fire tegn. Det er en simpel **rensning**, ikke validering af et eksisterende
postnummer. Adresse-jobbet importerer den; leveringsjobbet har ved start en
lokal kopi. Vis forskellen før øvelsen.

**Mulige spørgsmål**

- *Hvad får vi ud af fælles kode?* – En ændring kan samles ét sted, og den
  fælles adfærd kan testes ét sted – hvis begge jobs faktisk bruger funktionen.
- *Er fire tegn nok til at vide, at postnummeret er gyldigt?* – Nej. En
  format- eller referencekontrol skal laves særskilt.

## Slide 11 – Hvad skal være fælles?

Drøft ansvar: en funktion, der anvendes af flere jobs og har samme aftalte
betydning, er en kandidat til et fælles modul. Lad job-specifik rækkefølge og
kilder blive i jobbet. Fælles kode bør have tydelige argumenter og resultater;
undgå at starte jobs, åbne databaseforbindelser eller læse hemmeligheder blot
som en konsekvens af import. Et fælles modul bør ikke afhænge af et bestemt
job, da det kan skabe tæt kobling eller cirkulære imports.

**Mulige spørgsmål**

- *Skal al gentaget kode flyttes?* – Nej. To lignende regler kan have forskellig
  betydning eller udvikle sig forskelligt; undersøg ansvaret først.
- *Skal fælles kode være en class?* – Nej. En funktion er ofte nok til en
  afgrænset operation uden vedvarende tilstand.

## Slide 12 – Før du ændrer fælles kode

Vis, at en fælles ændring kan påvirke flere jobs. Find brugerne, afklar deres
forventninger, og kør både jobs og relevante tests. Testene i eksemplet
kontrollerer rensningsfunktionen og fejl i CSV-læsning; de dokumenterer ikke, at begge
jobs importerer den samme funktion. Det undersøges særskilt i øvelsen.

**Mulige spørgsmål**

- *Kan en test bevise, at alle jobs virker?* – Nej. Den kontrollerer kun de
  situationer, den faktisk dækker.
- *Hvordan undgår vi at ødelægge andre jobs?* – Undersøg brugerne, aftal
  kontrakten, lav målrettede tests og kontrollér relevante jobs.

## Slide 13 – Øvelse 1: Find rundt og genbrug

**20 minutter · to og to.** Brug øvelse 1 i
[øvelsesvejledningen](./oevelsesvejledning.md). Deltagerne følger
adresse-jobbet og erstatter derefter leveringsjobbets lokale kopi med import
fra `faelles.postnumre`. Begge jobs skal give samme resultat som før, og
funktionsidentiteten skal være fælles. Gennemgå løsningen og spørg, hvorfor
jobbene ikke starter ved import.

## Slide 14 – Fra dataaftale til datavarehus

**Forslag: 45 minutter til dette afsnit inklusive filkilder.** Start med den
overordnede aftale og følg data fra kilde til destination. Afsnittet og dets
øvelse er endnu ikke færdigudviklet.

## Slide 15 – Følg dataflowet

Gennemgå skitsen fra aftale til fil, læsning, eventuel validering, dlt og
destination. En datakontrakt kan beskrive aftalen, men er ikke altid
tilgængelig. SQL Server er et eksempel på destination; om den er selve
datavarehuset eller et trin på vejen afhænger af den faktiske løsning. Aftal,
hvordan data føres videre i deltagernes arkitektur.

**Mulige spørgsmål**

- *Skal alle filer have en ODCS-kontrakt?* – Nej. ODCS er en mulighed, ikke
  en forudsætning for at læse en fil.
- *Håndhæver dlt automatisk hele kontrakten?* – Nej. Undersøg og implementér
  de nødvendige kontroller; en aftale er ikke i sig selv en validering.

## Slide 16 – CSV, JSON og XML som kilder

Sammenlign strukturen i de tre filformater og vis, hvordan de kan omsættes til
rækker i Python. Dette er en del af de 45 minutter til dataflow og filkilder.
Brug eventuelt
[dlt-inspirationen](../../inspiration/dlt/README.md) som udgangspunkt, men
tilpas eksemplerne til kursisternes faktiske data og arkitektur.

## Slide 17 – dlt: resources og pipelines

**Forslag: 50 minutter** til introduktion, demonstration og fælles drøftelse.
Brug [dlt-inspirationen](../../inspiration/dlt/README.md) og de tilhørende
filer. En selvstændig dlt-øvelse er endnu ikke udarbejdet.

**Forberedelse:** Vælg et Python-miljø med `dlt[mssql]` og PyYAML. SQL Server
kræver desuden en separat installeret ODBC-driver 17 eller 18. Aftal
testdatabase, rettigheder, TLS og sikker håndtering af credentials. Uden
databaseadgang kan filerne og resources stadig vises med `--vis`; gennemgå da
indlæsningen i koden uden at påstå, at den er afprøvet.

## Slide 18 – Hvad gør dlt?

dlt er et Python-bibliotek til at flytte data fra Python til en destination.
Forklar de tre trin: Extract udfører læsningen, normalize omsætter data til et
format og schema til destinationen, og load afleverer dem. I eksemplet er det
Python-funktioner, der læser CSV, JSON og XML. dlt styrer ikke automatisk alle
filformater eller forretningsregler.

**Mulige spørgsmål**

- *Er dlt selve databasen?* – Nej. dlt indlæser data i en destination, her
  SQL Server.
- *Er dlt en universel fillæser?* – Nej. Eksemplet bruger Python til at
  læse filerne; dlt har også særlige sources og readers til forskellige kilder.

## Slide 19 – De vigtigste begreber

Brug én fil som eksempel på en resource. En source grupperer beslægtede
resources, men er ikke nødvendig for at bruge en enkelt resource. Pipelinen
har navn og tilknyttes en destination. Et dataset samler tabeller; på SQL
Server svarer det til et databaseschema.

**Mulige spørgsmål**

- *Er en source det samme som en fil?* – Ikke nødvendigvis. En dlt-source
  er en logisk samling resources, som fx kan læse flere filer.
- *Er dataset det samme som databasen?* – Nej. Her er databasen destinationens
  eksisterende database, mens dataset angiver et schema i den.

## Slide 20 – En resource læser en fil

Dette er et lille, alternativt eksempel på en resource, som genbruger
`laes_csv` fra `inspiration/dlt/examples.py`. Vis læsefunktionen: den bruger
`csv.DictReader` og afgiver dictionaries med `yield`. Decoratoren gør funktionen
til en dlt-resource og navngiver den `adresser_csv`. `yield from` sender
resultaterne videre. Fortsæt med næste slide; eksemplet køres fra mappen
`inspiration/dlt`, hvor `examples.py` og datafilen ligger.

**Mulige spørgsmål**

- *Hvornår læses filen?* – Når den returnerede resource gennemløbes, fx i en
  løkke eller af `pipeline.run`, ikke bare fordi funktionen defineres.
- *Validerer resource-decoratoren rækkerne?* – Nej, ikke de aftalte
  forretningsregler. Læseren har enkelte formatkontroller; andet skal aftales.

## Slide 21 – Se data uden en database

Fortsæt det foregående eksempel i samme script, og vis rækkerne i terminalen.
Resource'en kan gennemløbes uden en pipeline eller en database. Eksemplets
relative filsti forudsætter, at den aktuelle arbejdsmappe er
`inspiration/dlt`. Man kan også køre `python examples.py csv --vis`.

**Mulige spørgsmål**

- *Er data nu gemt i SQL Server?* – Nej, de er kun læst og vist.
- *Kan JSON og XML også bruges?* – Ja, med passende læsefunktioner, som i
  kursuseksemplet. De leverer ligeledes dictionaries til hver sin resource.

## Slide 22 – En source samler resources

Eksemplet importerer de eksisterende resources fra `examples.py`. `None`
betyder her, at den lille valgfrie kontraktkontrol ikke anvendes. Source'en
returnerer CSV- og JSON-resourcen. De har forskellige navne og bliver normalt
til hver sin tabel. Filerne indeholder samme eksempeladresser, så dette er en
demonstration af gruppering, ikke to uafhængige datasæt. En oprettet source kan
gives til `pipeline.run(adressekilder())`.

**Mulige spørgsmål**

- *Skal jeg altid skrive en source?* – Nej, en resource kan gives direkte
  til pipelinen.
- *Hvornår læses filerne?* – Resource-funktionerne læses normalt ved
  gennemløb. Selve source-funktionen kaldes derimod, når `adressekilder()`
  oprettes; undgå at lægge selve filindlæsningen dér.

## Slide 23 – Opret en pipeline

Gennemgå pipeline-navn, destination og dataset. `pipeline_name` identificerer
pipelinen og bruges blandt andet til dens lokale state og schema. `mssql`
angiver SQL Server som destination; `kursus_dlt` er her databaseschemaet.
At oprette pipeline-objektet indlæser ikke filen. Fortsæt på næste slide.

**Mulige spørgsmål**

- *Hvor angives brugernavn og adgangskode?* – I godkendt konfiguration eller
  miljø, ikke i koden. Se opsætningen i dlt-inspirationens README.
- *Oprettes databasen automatisk?* – Eksemplet forudsætter en eksisterende
  database. dlt kan oprette schema og tabeller, hvis kontoen har rettigheder.

## Slide 24 – Kør pipelinen

Fortsæt eksemplet fra forrige slide i samme script. `csv_kilde` kommer fra
`examples.py`; `None` fravælger eksemplets valgfrie kontraktkontrol.
`pipeline.run` udfører indlæsningen og returnerer information om den. Resultatet
kan undersøges i terminalen og med SQL i den aftalte testdatabase. Et kald til
`pipeline.run(adressekilder())` kan i stedet indlæse source'ens resources.

**Mulige spørgsmål**

- *Kan jeg afprøve dette kald uden SQL Server?* – Ikke med denne destination:
  brug `--vis` til at undersøge læsningen uden database.
- *Er en gennemført indlæsning en garanti for datakvalitet?* – Nej. Schema
  og nødvendige forretningsregler skal vurderes og kontrolleres særskilt.

## Slide 25 – Schema og tabeller

dlt kan udlede kolonner og typer fra data og oprette eller udvide schemaet
afhængigt af konfigurationen. I CSV-eksemplet leverer læseren tekstværdier;
kontrollér, om de ønskede SQL-typer stemmer. Resource-navnet er normalt
tabelnavnet, men det kan konfigureres. Indlejrede lister kan medføre yderligere
tabeller, og dlt tilføjer metadata til at forbinde og spore indlæsninger.

**Mulige spørgsmål**

- *Er et udledt schema en dataaftale?* – Nej. Det beskriver, hvad dlt har
  udledt eller fået angivet, ikke nødvendigvis alle aftalte krav.
- *Hvad hvis der kommer en ny kolonne?* – Det afhænger af schema og eventuelt
  schema contract. Aftal, om ændringen skal accepteres eller afvises.

## Slide 26 – Hvad sker der ved genkørsel?

`append` er standard og tilføjer rækker, så gentagen indlæsning af samme fil
normalt giver dubletter. `replace` erstatter data for den pågældende
resource-tabel og må kun bruges, når det er aftalt. `merge` kan sammenflette
på nøgler. Kodeuddragets `resource` er en allerede oprettet resource, fx
`csv_kilde(MAPPE / "adresser.csv", None)`; kør kun mod et testdatasæt.

**Mulige spørgsmål**

- *Fjerner merge rækker, der er forsvundet fra filen?* – Ikke automatisk i
  det viste eksempel. Sletninger kræver en separat aftalt strategi.
- *Hvad hvis samme id optræder flere gange?* – Vælg og kontrollér en stabil,
  entydig nøgle; resultatet ved dubletter er ikke nødvendigvis entydigt.

## Slide 27 – State og inkrementel læsning

dlt gemmer pipeline-state og schema lokalt og synkroniserer state med
destinationen. Inkrementel læsning kan fx baseres på en ændringsdato, så kun
nye eller ændrede data udtrækkes efter kildens muligheder. Det kræver en
pålidelig cursor og overvejelser om forsinkede data og sletninger.
Fileksemplet har ingen inkrementel cursor: hele filen læses igen.

**Mulige spørgsmål**

- *Læser merge kun nye rækker?* – Nej. Merge handler om skrivningen i
  destinationen; en kilde kan stadig læse alle rækker.
- *Kan vi bare ændre pipeline-navnet?* – Det kan ændre, hvilken lokal state
  der anvendes. Aftal navne, miljøadskillelse og genkørsel først.

## Slide 28 – Forbindelse og sikkerhed

Vis installations- og opsætningsafsnittet i
[dlt-inspirationen](../../inspiration/dlt/README.md). Pakken `dlt[mssql]`
indeholder Python-afhængighederne; Microsofts ODBC-driver installeres separat.
De konkrete eksempler bruger også PyYAML. Database og rettigheder skal være
aftalt, og credentials skal opbevares sikkert uden for Git. Følg
organisationens TLS- og autentifikationskrav.

**Mulige spørgsmål**

- *Skal alle have databaseadgang for at se eksemplet?* – Nej, `--vis` læser
  filerne uden databaseforbindelse.
- *Må connection strings lægges i repositoryet?* – Ikke med hemmeligheder.
  Brug en godkendt metode til konfiguration og credentials.

## Slide 29 – Prøv de tre filkilder

Kør kommandoerne fra repositoryets rod, eller kør Python-kommandoerne fra
`inspiration/dlt`. Vis filerne og sammenlign de dictionaries, der udskrives.
Følg én række gennem `laes_csv`, `csv_kilde` og kaldet til `pipeline.run` i
`examples.py`. Med en klargjort testdatabase kan underviseren demonstrere
`python examples.py csv --indlaes` og kontrollere tabellen med SQL. Uden
testdatabase gennemgås pipeline-koden uden databasekørsel.

**Mulige spørgsmål**

- *Hvorfor viser de tre formater de samme værdier?* – Filerne indeholder de
  samme opdigtede adresser i forskellige formater.
- *Indlæser `--vis` data?* – Nej, den gennemløber resourcen og skriver
  rækkerne til terminalen.

## Slide 30 – Python i den eksisterende arkitektur

**Forslag: 15 minutter.** Knyt projektforståelsen til et konkret load-job:
Hvor kaldes koden fra, og hvilke dele findes allerede? Afsnittet er en skitse;
det konkrete integrationspunkt skal afklares, før demonstrationen udarbejdes.

## Slide 31 – Hvor passer ændringen ind?

Brug startprojektets opdeling mellem jobs, fælles moduler og konfiguration som
en enkel illustration, ikke som deltagernes faktiske arkitektur. Følg et
entry point og tal om, hvilke aftaler der skal bevares, når en ny kilde eller
et load tilføjes. Undersøg også, om et eksternt værktøj starter jobbet, og
hvem der ejer konfiguration og fejlhåndtering.

**Mulige spørgsmål**

- *Skal al kode flyttes til fælles moduler?* – Nej. Saml kun ansvar, der
  faktisk er fælles, og behold jobspecifik logik i jobbet.
- *Hvordan kører jobbet i deltagernes miljø?* – Det skal afklares i den
  konkrete arkitektur; øvelsesprojektets terminalkørsel er blot et eksempel.

## Slide 32 – Datakvalitet

**40 minutter: ca. 20 minutters oplæg og demonstration og 20 minutters
øvelse.** Forklar, at kvalitet er relateret til den anvendelse og de aftaler,
data skal opfylde. I dag illustrerer vi det med nogle enkle adresser og konkrete
regler – ikke med en udtømmende kvalitetsvurdering.

## Slide 33 – Hvad er datakvalitet?

**Fortæl:** Fuldstændighed handler eksempelvis om, at et påkrævet vejnavn
findes. Gyldighed kan være et krav om et bestemt format. Entydighed betyder
her, at samme id ikke forekommer flere gange i filen. Andre dimensioner, såsom
aktualitet og korrekthed, kræver ofte mere kontekst eller en referencekilde.

**Mulige spørgsmål**

- *Er et postnummer med fire cifre altid korrekt?* – Nej. Formatkontrollen viser
  kun, at værdien opfylder den enkle regel; den kontrollerer ikke, om
  postnummeret eksisterer eller passer til adressen.
- *Er datakvalitet det samme som validering?* – Nej. Validering er en måde at
  kontrollere udvalgte krav på; kvalitet er bredere og afhænger af formålet.

## Slide 34 – Fra aftale til kontrol

Gennemgå reglerne: `vejnavn` og `id` skal være udfyldt, id skal være entydigt,
og postnummeret skal bestå af fire cifre. Rækkerne i øvelsen er opdigtede.
Illustrér forskellen på en kontrakt, som beskriver reglerne, og kontrollen,
som aktivt skal implementere dem.

ODCS er en mulig standard til at beskrive en aftale; ikke alle kilder har en
kontrakt. dlt's schema contracts styrer schemaændringer og er ikke det samme
som ODCS eller automatisk kontrol af alle forretningsregler.

**Mulige spørgsmål**

- *Kan dlt kontrollere det hele for os?* – Nej. dlt har muligheder for schema
  og validering, men konkrete forretningsregler skal vælges og håndhæves.
- *Er fire cifre altid det rigtige krav?* – Kun hvis det er aftalt for kilden.
  Eksemplet viser format, ikke en generel sandhed om alle adresser.

## Slide 35 – Én række bliver til en dataclass

Vis, at en `Adresse` samler fire navngivne felter. Uden standardværdier skal
alle fire argumenter gives ved oprettelse. `frozen=True` forhindrer almindelig
ændring af felterne efter oprettelsen. Men `str` er en typeannotation, ikke en
automatisk runtime-kontrol: en dataclass accepterer ellers også fx et heltal
eller en tom streng.

**Mulige spørgsmål**

- *Hvorfor er postnummer tekst?* – Det er en kode, ikke et tal til beregning.
  Tekst bevarer eventuelle foranstillede nuller.
- *Er alle felter dermed udfyldt?* – Nej. At et argument er angivet, betyder
  ikke, at det indeholder en gyldig værdi.

## Slide 36 – Kontrollér, når modellen oprettes

Gennemgå `__post_init__`, som kaldes efter dataclassens genererede
`__init__`. Eksemplet viser kun vejnavn; i øvelsen tilføjes typekontrol for
alle felter og regler for id og postnummer. Ved regelbrud rejses `ValueError`,
så en ugyldig model ikke afleveres som et vellykket resultat. Løsningen samler
flere fejl på én række i samme undtagelse.

**Mulige spørgsmål**

- *Validerer `frozen=True` data?* – Nej, det forhindrer almindelige ændringer
  efter oprettelse; kontrollerne skal stadig implementeres.
- *Findes der biblioteker med mere automatisk validering?* – Ja, fx Pydantic,
  som også kan bruges med dlt. Det er et alternativ, ikke noget den almindelige
  dataclass gør automatisk.

## Slide 37 – Fra filrække til model

Eksemplet viser mapping af en dictionary til modellen med `Adresse(**raekke)`.
Det forudsætter, at feltnavnene passer. En CSV-læser leverer normalt tekst;
JSON kan også levere tal og null, som typekontrollen skal tage stilling til.
Fang `ValueError` dér, hvor der er en aftalt strategi for ugyldige rækker.
Forkerte feltnavne eller et forkert antal felter kræver særskilt håndtering.

Modellen kontrollerer én række. Entydighed af id er derimod en regel på tværs
af rækker og kontrolleres separat, før en adresse betragtes som godkendt til
indlæsning. Den aktuelle øvelse rapporterer alene og indlæser ikke til dlt.

**Mulige spørgsmål**

- *Er modellen alene nok til at sikre datakvaliteten?* – Nej. Dubletter,
  referencer og manglende rækker kan kræve kontrol på tværs af datasættet.
- *Læser dlt automatisk en ODCS-kontrakt ind i modellen?* – Ikke her. En
  kontrakt skal oversættes til de regler, løsningen faktisk håndhæver.

## Slide 38 – Hvad gør vi ved fejl?

Diskutér, hvordan fejl håndteres: stop hele jobbet, adskil ugyldige rækker
til senere behandling, eller fortsæt med en synlig advarsel. Løsningen afhænger
af datakritikalitet, aftale, sporbarhed og muligheder for genkørsel.
Øvelsen indlæser ikke data; den rapporterer fejl og tæller rækker.

**Mulige spørgsmål**

- *Må man bare droppe en ugyldig række?* – Ikke uden en aftale. Det kan skabe
  skjult datatab. Dokumentér, hvad der skete, og hvem der følger op.
- *Skal jobbet altid stoppe?* – Ikke nødvendigvis. Et job med meget kritiske
  data kan kræve stop; andre kan bruge en godkendt karantæneproces.

## Slide 39 – Øvelse 4: Kontrollér adresser

**20 minutter · to og to.** Brug øvelse 4 i
[øvelsesvejledningen](./oevelsesvejledning.md). Startprojektet har modellen
uden validering og tæller rækker; deltagerne tilføjer `__post_init__`, opretter
modeller og kontrollerer dubletter separat. Den medfølgende fil giver seks
rækker: to gyldige og fire ugyldige. Ved tidspres kan parrene først nøjes med
vejnavn og postnummer og derefter gennemgå hele løsningen sammen.

## Slide 40 – Logging og afvikling

**30 minutter: ca. 15 minutters oplæg og demonstration og 15 minutters
øvelse.** Brug Python-standardbiblioteket `logging`. Vis tre mulige
destinationer: terminal, fil og SQL Server. Databaseeksemplet er en
demonstration, ikke et produktionsklart audit-system.

**Forberedelse:** Terminal og fil kræver kun Python. Til databaseeksemplet skal
underviseren på forhånd klargøre en aftalt SQL Server-testdatabase, ODBC-driver
17 eller 18, `pyodbc`, tabellen og en sikker forbindelse som beskrevet i
øvelsesvejledningen. Uden databaseadgang kan klassen stadig køre øvelsen og
gennemgå databasehandlerens kode.

## Slide 41 – Hvorfor logge?

En log fortæller, hvad et job gjorde, og hvor det gik galt. For et load kan
man eksempelvis logge jobstart, antal kontrollerede rækker, antal afviste
rækker og jobslut. Log ikke hele rækker, credentials eller oplysninger, der
kan identificere personer. Følg organisationens regler.

**Mulige spørgsmål**

- *Hvorfor ikke bare bruge `print`?* – `logging` giver niveauer, formatering
  og mulighed for at sende samme hændelse til flere destinationer.
- *Er en log en erstatning for fejlhåndtering?* – Nej. Fejl skal håndteres
  eller sendes videre; en logbesked gør ikke et fejlet job vellykket.

## Slide 42 – Vælg et niveau

Forklar niveauerne og deres rækkefølge: DEBUG, INFO, WARNING, ERROR, CRITICAL.
En logger på INFO udelader DEBUG, men accepterer INFO og højere niveauer;
hver handler kan derudover have sin egen grænse. Niveaunavne hjælper med at
filtrere, men der er ingen universel regel for alle situationer.

**Mulige spørgsmål**

- *Hvorfor kan jeg ikke se min DEBUG-besked?* – Tjek loggerens og handlerens
  niveauer. Standardindstillinger kan også spille ind.
- *Er WARNING det samme som en fejl?* – Ikke nødvendigvis. Den kan beskrive
  noget uventet, mens jobbet fortsætter efter en aftalt regel.

## Slide 43 – En enkel logger: basicConfig

Kør eksemplet som et selvstændigt script. `basicConfig` konfigurerer
root-loggeren med en terminal-handler og en formatter. Den navngivne logger
`kursus` sender som standard sine beskeder videre til root-loggeren. Da niveauet
er INFO, vises både INFO og WARNING. Den indbyggede terminal-handler skriver
normalt til stderr, selv om det vises i terminalen.

`basicConfig` er praktisk til et lille selvstændigt program. Det gør normalt
ingenting, hvis root-loggeren allerede har handlers, fx i et notebook- eller
ETL-miljø. Aftal dér, hvem der ejer logging-konfigurationen, frem for blindt at
overskrive platformens opsætning.

**Mulige spørgsmål**

- *Skal jeg altid bruge `basicConfig`?* – Nej. Ved flere destinationer eller i
  en platform med eksisterende konfiguration kan eksplicitte handlers være
  mere passende.
- *Hvorfor ser jeg ikke INFO?* – Kontrollér, om logging allerede var
  konfigureret, og hvilke niveauer logger og handler bruger.

## Slide 44 – Hvad sker der med en logbesked?

Følg beskeden fra `logger.warning(...)`: Hvis loggeren er aktiveret for
niveauet, oprettes en `LogRecord` med blandt andet niveau, loggernavn,
tidspunkt, besked og eventuelle argumenter. Loggeren sender den til sine
handlers og som udgangspunkt videre til overordnede loggere. En handler kan
filtrere på niveau og bruge en formatter, inden den sender resultatet til sin
destination. Den samme hændelse kan behandles af flere handlers.

**Mulige spørgsmål**

- *Er en LogRecord bare en streng?* – Nej. Det er et objekt med felter som
  `levelname` og `created`; `getMessage()` giver den formaterede besked.
- *Hvorfor kan samme besked vises flere gange?* – Flere handlers eller
  videresendelse til en overordnet logger kan sende den til samme destination.

## Slide 45 – Opsæt en handler selv

Kør dette som et nyt, selvstændigt script – ikke som en fortsættelse af
`basicConfig`-eksemplet. Vis, at `getLogger` finder en navngiven logger,
`setLevel` vælger niveau, og at `StreamHandler` og `Formatter` sættes på
loggeren. `propagate = False` forhindrer, at hændelsen også sendes til
overordnede loggere. `StreamHandler()` uden argument skriver normalt til
stderr; øvelsens startkode vælger eksplicit stdout.

**Mulige spørgsmål**

- *Hvorfor skal jeg tilføje en handler?* – Handleren står for destinationen.
  Alternativt kan en handler på en overordnet logger modtage beskeden ved
  propagation.
- *Skal jeg sætte `propagate = False` overalt?* – Nej. Det bruges her for
  at holde demonstrationen selvstændig; i en applikation kan fælles
  konfiguration på en overordnet logger være hensigtsmæssig.

## Slide 46 – Tilføj en fil

Dette er en **fortsættelse af forrige slide**: `logger` og terminal-handleren skal
allerede være oprettet. `FileHandler` åbner `kursus.log` relativt til
arbejdsmappen. Når den føjes til samme logger, modtager terminal og fil den
samme INFO-hændelse. Formatterne kan være forskellige. Luk fil-handleren, når
den ikke længere bruges; løsningen til øvelse 5 viser det.

**Mulige spørgsmål**

- *Overskriver FileHandler filen?* – Som standard tilføjes der til filen.
  Aftal rotation og opbevaring ved længerevarende brug.
- *Hvor ligger filen?* – I den aktuelle arbejdsmappe ved kørsel, ikke
  nødvendigvis i samme mappe som Python-filen.

## Slide 47 – Forskellige niveauer pr. handler

Fortsæt med `logger`, `terminal` og `fil` fra de to foregående slides.
Loggerens niveau er INFO. Terminal-handleren accepterer kun WARNING og
derover, mens fil-handleren også accepterer INFO. Kør begge kald og vis
terminalen og filen: INFO står kun i filen; WARNING står begge steder.

**Mulige spørgsmål**

- *Kan filen modtage DEBUG, hvis kun dens niveau sættes til DEBUG?* – Ikke her:
  loggeren er sat til INFO og opretter derfor ikke den DEBUG-hændelse.
- *Hvad hvis begge niveauer er INFO?* – Så modtager begge handlers både INFO
  og WARNING i dette eksempel.

## Slide 48 – Bag kulissen: en handler

Kør eksemplet som et selvstændigt script. `VisHandler` arver fra
`logging.Handler` og implementerer `emit(record)`. Når loggeren kaldes,
sender logging-biblioteket en `LogRecord` til handleren; `emit` viser niveau og
besked. Denne handler bruger `print` for at synliggøre mekanismen – normalt
bruges `StreamHandler` til terminalen.

**Mulige spørgsmål**

- *Kalder vi selv `emit`?* – Normalt ikke. Logging-infrastrukturen kalder den
  for de hændelser, handleren modtager.
- *Bruger dette eksempel en `Formatter`?* – Nej. Det læser selv felterne fra
  `record`. En handler kan i stedet kalde `self.format(record)`.

## Slide 49 – Log til SQL Server

Vis [databaseeksemplet](../../ovelser/dag1/logging/database_demo.py). En
specialiseret `logging.Handler` modtager en `LogRecord` og udfører et
parameteriseret INSERT i en eksisterende tabel. Forbindelsesoplysninger læses
fra en miljøvariabel og må ikke skrives i kode eller vises i loggen.
Kør demonstrationen kun mod den aftalte testdatabase og vis derefter
SELECT-forespørgslen fra vejledningen.

Eksemplet åbner en forbindelse for hver besked for at gøre mekanismen tydelig;
det kan være langsomt. En databasefejl stopper demonstrationen, så logtab ikke
skjules. I produktion skal man aftale ydeevne, genforsøg, kø, fejlpolitik,
drift og adgang. Platformens logopsamling kan være en enklere løsning.

**Mulige spørgsmål**

- *Har Python en indbygget handler til SQL Server?* – Nej. Eksemplet bruger en
  selvskrevet handler og `pyodbc`; andre integrationer kan eksistere.
- *Hvad hvis databasen er nede?* – Dette eksempel fejler eksplicit. I et rigtigt
  job skal teamet vælge og teste den ønskede fejlpolitik.

## Slide 50 – SQL Server: hvad gør emit?

Dette er et **uddrag**, ikke et selvstændigt script. Vis den fulde
[databasehandler](../../ovelser/dag1/logging/database_demo.py): `emit` får
en LogRecord, beregner UTC-tidspunktet, åbner en forbindelse, indsætter
tidspunkt, niveau og besked og committer. `?`-pladsholderne og separate værdier
er parameteriseret SQL; `closing` lukker forbindelsen. Sammenlign med
`VisHandler`: begge modtager en record, men destinationen er forskellig.

**Mulige spørgsmål**

- *Hvor kommer `tidspunkt` fra?* – Det beregnes ud fra `record.created` i
  den fulde metode og gemmes som UTC i tabellen.
- *Skriver Python automatisk til SQL Server?* – Nej, den brugerdefinerede
  handler bruger `pyodbc` og en konfigureret forbindelse.

## Slide 51 – Log nyttigt – og sikkert

Sammenlign “4 rækker afvist: 1 mangler vejnavn” med at skrive hele
inputrækker. Den første besked er ofte nok til drift; detaljeret fejlhåndtering
kan kræve en særskilt, adgangsbeskyttet proces. Også fejlmeddelelser og
stacktraces kan indeholde følsomme oplysninger.

**Mulige spørgsmål**

- *Må vi logge et id?* – Kun hvis det er tilladt og nødvendigt; id'er kan også
  identificere personer. Følg den lokale politik.
- *Hvor længe må loggen gemmes?* – Det afhænger af formål og gældende regler;
  aftal opbevaring og sletning med de ansvarlige.

## Slide 52 – Øvelse 5: Fra terminal til fil

**15 minutter · to og to.** Deltagerne udvider startkoden med en fil-handler,
formatter og niveauer. De sammenligner terminalen med filen og prøver DEBUG.
Gennemgå databaseeksemplet sammen; kør det kun, hvis testmiljøet er klar.
Brug øvelse 5 og de samlede løsninger i
[øvelsesvejledningen](./oevelsesvejledning.md).

## Slide 53 – Samlet praktisk case

**Forslag: 90 minutter inklusive opsamling.** Deltagerne arbejder med et
simpelt load-scenarie i en eksisterende kodebase. Definér først startprojekt,
opgaver, arbejdsmåde, forventet resultat og løsningsforslag. Henvis derefter til
øvelsens nummer i vejledningen og afprøv forløbet i testmiljøet.

## Slide 54 – Opsamling og næste skridt

Saml op på dataflow, kilder, dlt og datakvalitet. Bed deltagerne forklare, hvor
de ville finde og ændre en given del af et load-job. Peg frem mod dag 2.
