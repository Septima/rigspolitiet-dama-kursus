# Python i VS Code – praktisk vejledning

En trinvis vejledning til at finde rundt i Python-kode, vælge miljø, køre og
debugge et program samt bruge tests, linting og formatering. Eksempler og
genveje er til VS Code på Windows. Menunavne kan variere lidt med version og
sprog.

Vejledningen bruger kursets [debug-projekt](../../ovelser/debugging/start/) og
supplerer [øvelse 5 i øvelsesvejledningen](./oevelsesvejledning.md#øvelse-5--find-fejlen-med-debuggeren).
Brug en kopi af øvelsesprojektet, ikke produktionskode eller virkelige data.
Når `main.py` køres, skriver den til `data/resultat.csv` og overskriver en
eksisterende fil med det navn.

> **Om billeder:** Undervejs er der beskrivelser af de screenshots, der skal
> indsættes. Gem dem i `img/python-vejledning/` ved siden af denne vejledning
> med de angivne filnavne. Brug opdigtede data, og skjul personoplysninger,
> adgangskoder, tokens og følsomme stier. Når et billede er klar, kan du
> erstatte beskrivelsen med fx
> `![Python-projekt i VS Code](img/python-vejledning/01-projekt.png)`.

## Overblik

```text
Åbn projekt → vælg Python-miljø → find koden
           → kør → sæt breakpoint → debug
           → ret → kør tests → gennemgå ændringen
```

| Begreb | Hvad er det? |
| --- | --- |
| **Interpreter** | Den Python-installation, der udfører koden. |
| **Virtuelt miljø** | En isoleret Python-opsætning med projektets egne pakker. |
| **Breakpoint** | Et sted, hvor debuggeren stopper, inden linjen udføres. |
| **Linting** | Analyse, der kan finde mulige fejl og problemer med kodestil. |
| **Formattering** | Automatisk tilpasning af kodens udseende, fx indrykning og mellemrum. |
| **Test** | Kode, der kontrollerer en forventet adfærd. |

## 1. Åbn projektet og kontrollér udvidelser

1. Åbn VS Code, og vælg **File → Open Folder...**.
2. Åbn din kopi af mappen `ovelser/debugging/start/` som projektmappe. Du
   skal kunne se `main.py`, `validering.py`, `config.py` og `data/` i Explorer.
3. Åbn **Extensions** med `Ctrl+Shift+X`, og kontrollér, at **Python** fra
   Microsoft er installeret og aktiveret. Udvidelsen bruger normalt også
   **Pylance** til kodehjælp og **Python Debugger** til debugging.
4. Hvis en nødvendig udvidelse mangler, følg organisationens regler for
   installation. VS Code og udvidelsen installerer ikke selve Python for dig.

> **Screenshot: `01-projekt.png`**
> Vis Explorer med den åbne projektmappe, `main.py`, `validering.py` og
> `data/`. Brug kun kursusprojektets opdigtede data.

## 2. Vælg Python og virtuelt miljø

Et projekt kan kræve en bestemt Python-version og bestemte pakker. Følg
projektets README og brug et miljø, som er aftalt for projektet.

1. Åbn en Python-fil, fx `main.py`.
2. Tryk `Ctrl+Shift+P`, og vælg **Python: Select Interpreter**.
3. Vælg det miljø, underviseren eller projektet anviser. Statuslinjen viser
   normalt den valgte Python-version eller miljøet.
4. Åbn **Terminal → New Terminal**. Undersøg, hvilken Python terminalen
   bruger:

   ```powershell
   python -c "import sys; print(sys.executable); print(sys.version)"
   ```

5. Sammenlign stien med det valgte miljø. En eksisterende terminal kan stadig
   bruge et andet miljø. Åbn en ny terminal eller brug projektets anvisning
   til aktivering, og kontrollér igen.

Hvis projektet skal have et nyt virtuelt miljø, kan du bruge **Python: Create
Environment** og følge dialogen. Vælg kun installation af projektets pakker
efter aftale. I Windows kan en interpreter i et almindeligt `.venv` fx ligge i
`.venv\Scripts\python.exe`. Spørg underviseren, hvis miljøet ikke vises.

> At aktivere et miljø i terminalen ændrer ikke nødvendigvis editorens valgte
> interpreter. Kontrollér begge steder.

> **Screenshot: `02-vaelg-interpreter.png`**
> Vis **Python: Select Interpreter** med et opdigtet eller sløret miljønavn
> og den valgte interpreter i statuslinjen.

## 3. Find rundt i koden

1. Åbn `main.py`. Find kaldet til `rens_raekke`.
2. Stil markøren på `rens_raekke`, og tryk `F12` (**Go to Definition**).
   Du kommer til definitionen i `validering.py`.
3. Tryk `Shift+F12` (**Find All References**) for at undersøge, hvor
   funktionen bruges.
4. Brug `Ctrl+P` til at åbne en fil ved navn, fx `config.py`. Brug
   `Ctrl+Shift+F` til at søge efter tekst i hele projektet.
5. Hold musen over et symbol for at se tilgængelig type- og signaturinformation.
   `Ctrl+Space` kan vise forslag, når du skriver kode.

Definitioner, referencer og forslag bygger på editorens analyse. Dynamisk
Python-kode kan være sværere at analysere; kontrollér altid den faktiske kode.

> **Screenshot: `03-navigation.png`**
> Vis `main.py` med markøren på `rens_raekke` og et eksempel på **Go to
> Definition** eller **Find All References**.

## 4. Kør programmet uden debugger

1. Åbn `main.py`.
2. Klik på pilen ved kør-knappen øverst i editoren, og vælg **Run Python
   File in Terminal**, eller kør i terminalen fra projektmappen:

   ```powershell
   python main.py
   ```

3. Åbn `data/resultat.csv`. Programmet kan godt afsluttes uden fejl og
   samtidig give et forkert resultat. I startprojektet kommer alle fire
   adresser med, og husnumrene ser forkerte ud.

Terminalen viser programmets output og eventuelle fejl. Et program, der kører
uden debugger, stopper ikke ved editorens breakpoints.

> **Screenshot: `04-koer-program.png`**
> Vis `main.py`, terminalen efter kørsel og eventuelt den opdigtede
> `data/resultat.csv`. Sørg for, at hele billedet kun viser kursusdata.

## 5. Sæt et breakpoint og start debugging

Et breakpoint stopper programmet **før** den markerede linje udføres.

1. Åbn `validering.py`, og find funktionen `rens_raekke`.
2. Klik i margenen til venstre for linjenummeret ved den første linje inde i
   funktionen, `renset = [felt.strip() for felt in raekke]`. En rød prik viser
   breakpointet. `F9` sætter eller fjerner også et breakpoint på den aktuelle
   linje.
3. Åbn `main.py` igen, så den er den aktive fil.
4. Vælg pilen ved kør-knappen → **Python Debugger: Debug Python File**.
   Alternativt kan du trykke `F5` og vælge **Python Debugger → Python File**,
   hvis VS Code spørger. Hvis der allerede er en konfiguration, bruger `F5`
   den valgte konfiguration – kontrollér dens entry point.
5. Programmet stopper, når det når `rens_raekke`. Den fremhævede linje er den
   **næste**, der skal udføres.

Åbn **Run and Debug** med `Ctrl+Shift+D`, hvis panelet ikke allerede er synligt.
Hvis programmet ikke stopper, så se fejlsøgningstabellen sidst i vejledningen.

> **Screenshot: `05-breakpoint.png`**
> Vis den røde prik ved første linje i `rens_raekke` samt **Run and Debug**
> med programmet stoppet på linjen.

## 6. Undersøg variabler og call stack

Mens programmet er stoppet:

1. Find `raekke` under **Variables**. Udvid listen, og se de enkelte felter.
   Den første inputrække indeholder vejnavn, husnummer og postnummer.
2. Hold musen over `raekke` i editoren for at se værdien.
3. Se i **Call Stack**. Her kan du vælge et kald og se, hvilken kode der
   førte frem til det aktuelle sted. Variablerne afhænger af det valgte kald.
4. Åbn **Debug Console**, og skriv fx `raekke[1]` og derefter `raekke[2]`.
   Konsollen evaluerer Python-udtryk i den valgte stack frame.
5. Tilføj eventuelt `raekke[1]` under **Watch** med `+`, så udtrykket vises
   ved næste stop.

Brug kun ufarlige udtryk: Et funktionskald i Debug Console kan også ændre
programtilstand eller udføre handlinger. Konsollen er ikke det samme som den
integrerede terminal.

> **Screenshot: `06-variabler-callstack.png`**
> Vis et stoppet program med **Variables**, en udvidet `raekke`, **Call
> Stack** og den fremhævede linje. Brug kursusdata.

## 7. Gå gennem koden

Brug debug-værktøjslinjen, mens programmet er stoppet:

| Handling | Genvej | Virkning |
| --- | --- | --- |
| **Continue** | `F5` | Fortsæt til næste breakpoint eller til programmet slutter. |
| **Step Over** | `F10` | Udfør den aktuelle linje uden at gå ind i dens funktionskald. |
| **Step Into** | `F11` | Gå ind i et funktionskald på linjen, hvis debuggeren kan. |
| **Step Out** | `Shift+F11` | Kør resten af den aktuelle funktion og stop i kalderen. |
| **Restart** | `Ctrl+Shift+F5` | Stop og start debug-sessionen igen. |
| **Stop** | `Shift+F5` | Afslut debug-sessionen. |

Prøv `F10` på den første linje i `rens_raekke`. Først **efter** at linjen er
udført, kan du undersøge den nye variabel `renset`. Fortsæt én linje ad
gangen, og undersøg, hvilket felt der behandles som postnummer. Følg derefter
øvelse 5 for at finde og rette årsagen.

> **Screenshot: `07-step.png`**
> Vis debug-værktøjslinjen med **Continue**, **Step Over**, **Step Into** og
> **Stop**, samt den aktuelle linje i editoren.

## 8. Betingede breakpoints og logpoints

Et almindeligt breakpoint kan stoppe mange gange i en løkke. Du kan vælge
kun at stoppe, når en betingelse er opfyldt:

1. Højreklik i margenen ved en udførbar linje i `rens_raekke`, fx ved
   `renset = ...`, og vælg **Add Conditional Breakpoint**.
2. Vælg en udtryksbetingelse, og skriv:

   ```python
   raekke[2].strip() == "80a0"
   ```

3. Start debug-sessionen igen. Den stopper, når rækken med dette postnummer
   når linjen. Fjern eller deaktivér andre breakpoints, hvis du vil se netop
   dette stop.

Et **logpoint** skriver i stedet en besked i Debug Console uden at stoppe.
Højreklik i margenen → **Add Logpoint**, og prøv `Postnummer: {raekke[2]}`.
Betingelser og logpoint-udtryk evalueres under kørslen; brug ikke udtryk med
uønskede sideeffekter eller følsomme data.

> **Screenshot: `08-betinget-breakpoint.png`**
> Vis et betinget breakpoint ved `rens_raekke` med udtrykket ovenfor.
> Alternativt vis et logpoint og dets output med opdigtede data.

## 9. Debug-konfiguration: launch.json

Til en enkel fil kan du starte debugging uden at oprette en fil. Har et job
brug for et fast startpunkt, en bestemt arbejdsmappe eller argumenter, kan du
gemme en debug-konfiguration i projektet:

1. Åbn **Run and Debug** (`Ctrl+Shift+D`).
2. Vælg **create a launch.json file** eller **Run → Open configurations**.
3. Vælg **Python Debugger → Python File**. VS Code opretter
   `.vscode/launch.json` i den åbne projektmappe.
4. Tilpas konfigurationen efter projektet. Med **debug-projektets mappe som
   åben projektmappe** kan et eksempel se sådan ud:

   ```json
   {
     "version": "0.2.0",
     "configurations": [
       {
         "name": "Debug adressejob",
         "type": "debugpy",
         "request": "launch",
         "program": "${workspaceFolder}\\main.py",
         "cwd": "${workspaceFolder}",
         "console": "integratedTerminal",
         "justMyCode": true
       }
     ]
   }
   ```

5. Vælg **Debug adressejob** øverst i **Run and Debug**, og start med `F5`.
   Kontrollér, at breakpointet rammes.

`program` er startfilen, `cwd` er arbejdsmappe, og `console` bestemmer, hvor
programmet køres. `justMyCode` holder som udgangspunkt fokus på projektets
egen kode. Konfigurationen bruger normalt den valgte interpreter, medmindre
den selv angiver en anden.

Har programmet kommandoargumenter, kan de angives i `args`, fx
`"args": ["--format", "csv"]` – **kun hvis programmet faktisk understøtter
dem**. Det gør dette `main.py`-eksempel ikke.

> **Vigtigt:** Undgå adgangskoder og tokens i `launch.json`, argumenter og
> Git. Brug projektets godkendte hemmelighedshåndtering. En lokal debug-kørsel
> er heller ikke nødvendigvis identisk med afvikling i et ETL-værktøj; afklar
> entry point, miljø, rettigheder og konfiguration.

> **Screenshot: `09-launch-konfiguration.png`**
> Vis en fiktiv `.vscode/launch.json` med `program`, `cwd` og den valgte
> konfiguration i **Run and Debug**. Skjul følsomme stier og værdier.

## 10. Indstillinger: bruger eller projekt?

Åbn indstillingerne med `Ctrl+,`. Søg fx efter **format on save**.

- **User** gælder for dine VS Code-vinduer på maskinen.
- **Workspace** gælder for den åbne projektmappe og kan overstyre
  brugerindstillingen. For en almindelig enkeltmappe gemmes
  projektindstillinger i `.vscode/settings.json`.
- **launch.json** bestemmer, hvordan en bestemt debug-konfiguration starter.
  Det er ikke det samme som editorens generelle `settings.json`.

Vælg først, om en ændring kun skal gælde dig eller projektet. Del kun
projektindstillinger via Git, når teamet har aftalt det; undgå personlige
absolutte stier og hemmeligheder.

> **Screenshot: `10-settings.png`**
> Vis Settings med fanerne **User** og **Workspace** og en søgning efter
> `format on save`. Skjul personlige indstillinger.

## 11. Problems og linting

**Problems** samler fejl og advarsler fra editorens analyse og eventuelle
linters. En advarsel er et signal, der skal undersøges – ikke en garanti for,
at koden fejler. Omvendt kan kode uden advarsler stadig indeholde fejl.

1. Åbn en Python-fil, og tryk `Ctrl+Shift+M` for **Problems**.
2. Klik på et problem for at gå til linjen. Hold musen over understregningen
   for at læse besked, kilde og eventuelt en regelkode.
3. Stil markøren ved problemet, og tryk `Ctrl+.` for **Quick Fix**, hvis en
   løsning tilbydes. Læs altid forslaget, før du anvender det.
4. Har projektet en aftalt linter, så kontrollér, at den tilhørende udvidelse
   er aktiveret. Eksempler er **Pylint** og **Ruff**. Installer eller ændr
   ikke værktøjer uden at følge projektets aftale.

Til en demonstration kan underviseren i en **kopi** af en fil tilføje
`import math` uden at bruge `math`. En konfigureret linter kan markere den som
et ubrugt import. Præcis besked og hvilke regler, der vises, afhænger af
linter og konfiguration. Fjern prøveændringen bagefter.

Et Pylance-problem som `reportMissingImports` kan skyldes et forkert valgt
miljø, en manglende pakke eller projektets importopsætning. Undersøg først
interpreter og projektets dokumentation; ignorér ikke bare advarslen.

> **Screenshot: `11-problems-lint.png`**
> Vis en opdigtet Python-fil med et ubrugt import, understregningen og
> **Problems** med linterens navn og besked.

## 12. Formatér kode

En formatter retter kodeopsætning; en linter undersøger mulige problemer. Et
projekt kan have begge dele – eller ingen af dem.

1. Åbn en Python-fil i en kopi af projektet.
2. Højreklik i editoren → **Format Document With...**.
3. Vælg **Configure Default Formatter...**, hvis nødvendigt, og vælg den
   formatter, projektet bruger. Den tilhørende udvidelse skal være installeret.
4. Brug **Format Document** eller `Shift+Alt+F`.
5. Gennemgå ændringerne i Git-diffen. Kør relevante tests; formatér ikke hele
   projektet uden aftale.

Indstillingen **Format On Save** kan slå formatering ved gem til, men brug
den kun i det omfang, det passer til projektets arbejdsgang.

> **Screenshot: `12-format-document.png`**
> Vis menuen **Format Document With...** og valg af formatter på en fiktiv
> fil. Vis gerne før/efter med en lille ændring i mellemrum.

## 13. Kør og debug tests

VS Codes **Testing**-panel kan vise tests fra `pytest` eller `unittest`.
Testprojektet skal have tests og det aftalte testværktøj tilgængeligt i det
valgte miljø. Debug-startprojektet i afsnit 1 indeholder ikke tests fra start.
Brug fx en kopi af
[det samlede øvelsesprojekt](../../ovelser/samlet-ovelse/start/), som har
`tests/test_validering.py`, eller den test, I selv har lavet i øvelse 5.

1. Åbn testprojektets mappe i VS Code, og vælg dets Python-miljø.
2. Åbn **Testing** via kolbeikonet. Hvis tests ikke er konfigureret, vælg
   **Configure Python Tests** eller `Ctrl+Shift+P` →
   **Python: Configure Tests**.
3. Vælg projektets framework, fx **pytest**, og testmappen. Hvis miljøet
   mangler pytest, kan VS Code forsøge at installere det; følg projektets
   installationsaftale.
4. Kør alle tests eller én bestemt test med play-knappen i **Testing**.
   Klik på en fejlet test for at læse fejlbeskeden.
5. Sæt et breakpoint i koden, og vælg **Debug Test** ved den relevante test.
   Gem både test og kode først, og undersøg derefter variabler og call stack.

Som alternativ kan du, fra testprojektets mappe og med det rigtige miljø,
køre `python -m pytest` i terminalen. En bestået test dækker kun den adfærd,
den faktisk kontrollerer.

> **Screenshot: `13-test-explorer.png`**
> Vis **Testing** med et par fiktive eller eksisterende kurstests samt
> knapperne til at køre og debugge én test.

## 14. Typiske problemer

| Problem | Undersøg først |
| --- | --- |
| `ModuleNotFoundError` eller `reportMissingImports` | Er den rigtige interpreter valgt? Er pakken installeret i netop det miljø? Følg projektets import- og installationsvejledning. |
| Terminal og editor bruger forskellig Python | Kontrollér editorens valg og kør `python -c "import sys; print(sys.executable)"` i terminalen. Åbn evt. en ny terminal. |
| Breakpoint rammes ikke | Start med **debug**, ikke almindelig kørsel. Kontrollér, at den rigtige fil og kodevej afvikles, og at breakpointet er aktivt på en udførbar linje. |
| En variabel findes ikke | Er programmet stoppet det rigtige sted? Vælg den relevante **Call Stack**-frame. Linjen, der opretter variablen, skal være udført. |
| Programmet finder ikke en fil | Kontrollér projektets stier og arbejdsmappe. Ved debug: se `cwd` i den valgte konfiguration. |
| Tests findes ikke | Er testmappen og frameworket konfigureret, og er testværktøjet tilgængeligt i miljøet? Se fejl og logs fra **Testing**. |
| Ingen lint eller formatering | Er projektets aftalte udvidelse installeret og aktiveret? Se **Output** for den relevante udvidelse og kontrollér dens konfiguration. |

## Hurtigt opslag

| Jeg vil ... | Genvej i Windows |
| --- | --- |
| Åbne en fil | `Ctrl+P` |
| Søge i projektet | `Ctrl+Shift+F` |
| Gå til definition / finde referencer | `F12` / `Shift+F12` |
| Vælge Python | `Ctrl+Shift+P` → **Python: Select Interpreter** |
| Åbne Run and Debug | `Ctrl+Shift+D` |
| Sætte/fjerne breakpoint | `F9` |
| Starte/fortsætte debugging | `F5` |
| Step over / ind / ud | `F10` / `F11` / `Shift+F11` |
| Stoppe debugging | `Shift+F5` |
| Se Problems / Quick Fix | `Ctrl+Shift+M` / `Ctrl+.` |
| Formatere dokument | `Shift+Alt+F` |

### Videre læsning

- [VS Code: Python debugging](https://code.visualstudio.com/docs/python/debugging)
- [VS Code: Python environments](https://code.visualstudio.com/docs/python/environments)
- [VS Code: Python linting](https://code.visualstudio.com/docs/python/linting)
- [VS Code: Python formatting](https://code.visualstudio.com/docs/python/formatting)
- [VS Code: Python testing](https://code.visualstudio.com/docs/python/testing)
