# Git i VS Code – praktisk vejledning

En trinvis vejledning til de Git-operationer, du bruger i det daglige: hente
kode, oprette en branch, gennemgå og gemme ændringer, dele dem med andre og
håndtere en konflikt. Eksemplerne bruger VS Code på Windows og Bitbucket i
browseren. Git-flowet er det samme på andre platforme, men menuer og navne kan
variere.

Brug vejledningen som opslagsværk, eller følg arbejdsgangen fra start til slut.
Hvis du vil afprøve en ukendt handling, så brug et testrepository frem for et
produktionsrepository.

## Overblik: fra ændring til fælles kode

```text
Klon repository → opdatér main → opret branch
       → redigér → gennemgå → stage → commit → push
       → pull request → review → merge → opdatér main
```

| Ord | Betydning |
| --- | --- |
| **Repository** | Projektets filer og historik. Du har en lokal kopi, og holdet har en fælles kopi på fx Bitbucket. |
| **Branch** | En udviklingslinje til dit arbejde. `main` er ofte den fælles hovedbranch. |
| **Changes** | Ændringer i din arbejdsmappe, som ikke er valgt til næste commit. |
| **Staged Changes** | De ændringer, du har valgt til næste commit. |
| **Commit** | Et gemt trin i den **lokale** Git-historik. |
| **Push / pull** | Push sender commits til fjernrepositoryet; pull henter og integrerer ændringer i din aktuelle branch. |
| **Pull request** | En anmodning om at få en branch gennemgået og flettet ind i en anden branch. |

## 1. Før du begynder

Du skal have Git og VS Code installeret, adgang til repositoryet og
eventuelt de loginoplysninger, organisationen kræver. Git er indbygget i
VS Codes brugerflade, men selve Git-programmet skal være installeret separat.
Find repositoryets klonadresse på Git-platformen, og kontrollér navnet på
projektets hovedbranch. Her bruges `main` som eksempel.

1. Åbn VS Code, og vælg **Terminal → New Terminal**.
2. Kontrollér, at Git er tilgængeligt:

   ```powershell
   git --version
   ```

3. Kontrollér navnet og e-mailadressen, som Git vil sætte på dine commits:

   ```powershell
   git config user.name
   git config user.email
   ```

   Mangler de, kan du sætte dem **kun for det åbne repository**:

   ```powershell
   git config --local user.name "Dit navn"
   git config --local user.email "din-arbejdsmail@example.dk"
   ```

   Brug dit navn og den e-mailadresse, der skal knyttes til dine commits, efter
   organisationens retningslinjer. De identificerer afsenderen af et commit og
   er ikke det samme som login til Bitbucket. Hvis du ikke har et repository
   åbent endnu, kan du sætte dem efter kloningen i næste afsnit.


![Git-version i terminalen](img/git-vejledning/01-git-terminal.png)

>VS Code med den integrerede terminal og resultatet af `git --version`.

## 2. Klon og åbn et repository

Kloning opretter en lokal kopi af et eksisterende fjernrepository med dets
historik. Du skal normalt kun klone én gang.

1. Åbn repositoryet på Bitbucket, og kopiér adressen via **Clone**.
2. I VS Code: Tryk `Ctrl+Shift+P` for at åbne kommandopaletten.
3. Skriv og vælg **Git: Clone**. Indsæt adressen.
4. Vælg en lokal mappe, hvor kopien skal ligge. Vælg derefter **Open**, når
   VS Code spørger, om repositoryet skal åbnes.
5. Hvis du bliver bedt om login, følg organisationens fremgangsmåde. Ved
   adgangsfejl skal du kontrollere adressen, din autentifikation og din
   adgang til repositoryet.

Har du allerede en lokal kopi, skal du i stedet vælge **File → Open Folder**
og åbne repositoryets mappe. Klon ikke igen bare for at hente nye ændringer.

**Kontrollér:** Projektets filer vises i Explorer, og branchens navn vises
normalt i statuslinjen nederst. Hvis du har flere repositories åbne, skal du
vælge det rigtige i **Source Control**.


> ![Git-version i terminalen](img/git-vejledning/02-klon-repository.png)
> Kommandopaletten med **Git: Clone**

## 3. Find rundt i Source Control

1. Klik på **Source Control**-ikonet i aktivitetslinjen, eller tryk
   `Ctrl+Shift+G`.
2. Se på repositoryets navn og den aktive branch.
3. Under **Changes** vises ændringer, der ikke er staged. Under
   **Staged Changes** vises dem, der er valgt til næste commit. Sektionerne
   kan være skjult, når de er tomme.
4. Klik på en ændret, tidligere sporet fil under **Changes** for at åbne
   diff-editoren. Her sammenlignes den valgte version med arbejdsfilen.
   Rødt markerer typisk fjernet indhold og grønt tilføjet. En ny, usporet
   fil har ingen tidligere Git-version at sammenligne med.

En fil kan have både staged og ikke-staged ændringer, hvis du redigerer den
igen efter staging. Undersøg derfor begge sektioner.

![Source Control og diff-editoren](img/git-vejledning/03-source-control-diff.png)
> Source Control viser ændrede filer; diff-editoren viser ændringerne i den valgte fil.

## 4. Hent nyt og opret en branch

Start fra en opdateret hovedbranch, så dit arbejde bygger på den nyeste fælles
kode. **Pull** ændrer din lokale branch og kan give konflikt, hvis der er
lokale ændringer; undersøg dem først.

1. Se efter ændringer i Source Control. Er der ufærdigt arbejde, så gennemgå
   det og commit det på den rigtige branch, før du skifter. Skift ikke branch,
   før du ved, hvad der skal ske med ændringerne.
2. Klik på branchens navn nederst, og vælg `main` – eller den hovedbranch,
   projektet bruger.
3. Åbn `Ctrl+Shift+P` → **Git: Pull**. Kontrollér, at operationen lykkes.
4. Klik igen på branchens navn → **Create new branch...**.
5. Skriv et beskrivende, unikt navn, fx `feature/ret-vejnavn`, og tryk Enter.
   Den nye branch oprettes fra den branch, du står på, og bliver aktiv.
6. Kontrollér navnet nederst i VS Code.

En branch oprettet her er først **lokal**. Den deles ikke, før den publiceres.
Følg projektets navngivning og regler for branches.


![Git-version i terminalen](img/git-vejledning/04-opret-branch.png)
> Oprettelse af ny branch.

## 5. Ret, gennemgå og vælg ændringer

1. Åbn den fil, du vil ændre, foretag ændringen, og gem med `Ctrl+S`.
2. Åbn **Source Control**, og klik på filen under **Changes**.
3. Gennemgå diffen: Er det kun den ønskede ændring? Har du undgået
   adgangskoder, tokens, personoplysninger og andre følsomme data?
4. Hold musen over filen, og klik **+** (**Stage Changes**).
5. Filen flyttes til **Staged Changes**. Klik på den dér, og kontrollér, hvad
   det næste commit kommer til at indeholde.

Staging vælger en version af ændringen til næste commit; det publicerer ikke
noget. Vil du ikke have en staged fil med alligevel, klikker du **−**
(**Unstage Changes**) ved filen. Det fjerner den fra staging, men bevarer
ændringen i arbejdsfilen.

> ![Git-version i terminalen](img/git-vejledning/05-stage-aendringer.png)
> Staged og ikke staged ændringer i changes.

## 6. Lav et commit

1. Kontrollér, at kun de ønskede ændringer står under **Staged Changes**.
2. Skriv en kort, konkret besked i **Message**, fx `Ret kontrol af vejnavn`.
3. Klik **Commit**.
4. Kontrollér, at de valgte ændringer ikke længere står som staged.

Commit er nu gemt i din **lokale** historik. Det er ikke sendt til Bitbucket.
Hvis VS Code spørger, om ikke-stagede ændringer skal stages automatisk, så
stands og kontrollér, hvad der vil komme med, før du accepterer.

> ![Git-version i terminalen](img/git-vejledning/06-commit.png)
> Commit og indsættelse af commit-besked


## 7. Publicér og push

1. Stå på din egen branch, og kontrollér branchens navn.
2. Første gang: Klik **Publish Branch**, hvis knappen vises. Det opretter
   fjernbranchen og sender dine lokale commits.
3. Næste gang du har lavet et commit, kan du vælge **Git: Push** fra
   kommandopaletten eller bruge den relevante push-knap i Source Control.
4. Kontrollér resultatet i VS Code og eventuelt under **Branches** på
   Bitbucket.

**Sync Changes** er ikke det samme som kun push: Den henter og integrerer først
ændringer og sender derefter dine commits. Vælg en eksplicit handling, når du
vil vide præcis, hvad der sker. Hvis push afvises, fordi fjernbranchen er
opdateret, så hent ændringerne med **Git: Fetch**, gennemgå dem, og integrér
dem efter teamets arbejdsgang, før du prøver at pushe igen. Brug ikke force
push til at omgå afvisningen.

## 8. Opret en pull request og få review

Eksemplet bruger Bitbucket i browseren til pull requests. Det kræver, at din
branch er pushet, og at du har adgang til repositoryet. På andre platforme
kan knapperne hedde eller være placeret anderledes.

1. Åbn repositoryet på Bitbucket, og vælg **Pull requests** → **Create pull
   request**. Knappens placering kan variere mellem Bitbucket-versioner.
2. Vælg din branch som **source** og projektets målbranch, fx `main`, som
   **destination**. Kontrollér begge navne.
3. Skriv en titel og en kort beskrivelse af **hvad** og **hvorfor**.
4. Tilføj en reviewer, hvis det er muligt, og opret pull requesten.
5. Revieweren åbner ændringerne, fx **Diff**, læser dem og kommenterer eller
   godkender efter projektets regler.
6. Skal du rette noget, så bliv på samme branch, lav ændringen, commit og push
   igen. Pull requesten opdateres med de nye commits.
7. Når eventuelle checks og godkendelser er på plads, merges pull requesten
   i Bitbucket af en person med de nødvendige rettigheder.

Et push er ikke en pull request, og en pull request er ikke det samme som
merge. Følg repositoryets regler for review og merge.

> **Screenshot: `08-pull-request.png`**
> Vis oprettelse af en pull request i et testrepository med kildebranch,
> målbranch, titel og reviewer. Slør navne og andet følsomt.

## 9. Opdatér main efter merge

1. Kontrollér, at du ikke har ufærdige lokale ændringer, som kan forhindre
   branchskift.
2. Klik på branchens navn, og vælg `main`.
3. Vælg **Git: Pull** i kommandopaletten, og kontrollér, at den gennemføres.
4. Kontrollér, at ændringen nu findes lokalt. Opret næste branch fra den
   opdaterede hovedbranch.

At en pull request er merget på Bitbucket, opdaterer ikke i sig selv din
lokale `main`. Du kan slette en gammel branch senere, når du har kontrolleret,
at den er merget, og at projektets regler tillader det.

> **Screenshot: `09-opdater-main.png`**
> Vis `main` i statuslinjen og kommandopaletten med **Git: Pull**. Brug et
> testrepository uden fortroligt indhold.

## 10. Se historik

Åbn **Source Control Graph** i Source Control for at se commits og branches.
Vælg et commit for at undersøge, hvilke filer og ændringer det indeholder.
For en enkelt fil kan du også åbne den og se **Timeline** i Explorer.

Som supplement kan du åbne VS Codes terminal i repositoryet og bruge:

```powershell
git status
git --no-pager log --oneline -5
```

`git status` viser branch og arbejdsstatus. Loggen viser op til fem commits;
de korte id'er identificerer commits, ikke branch-navne.

> **Screenshot: `10-git-historik.png`**
> Vis Source Control Graph med et par fiktive commits og branchnavne.
> Slør personnavne og andre følsomme oplysninger.

## 11. Løs en merge-konflikt

En konflikt betyder, at Git ikke selv kan kombinere ændringer. Aftal med en
kollega, hvad det færdige resultat skal være. Dette eksempel er en **merge**
af den opdaterede hovedbranch ind i din egen branch, fx for at gøre en åben
pull request klar.

1. Kontrollér, at dine ændringer er committet, og at du står på din egen
   feature-branch – ikke på `main`.
2. Vælg **Git: Fetch** i kommandopaletten. Fetch henter information om
   fjernbranches uden at flette den ind i dine arbejdsfiler.
3. Vælg **Git: Merge...**, og vælg `origin/main` eller den relevante
   opdaterede fjern-hovedbranch. Hvis Git kan kombinere ændringerne, er der
   ingen konflikt; ellers stopper merge-processen.
4. Se under **Merge Changes** i Source Control, og åbn en konfliktfil.
5. Vælg **Resolve in Merge Editor**, hvis knappen vises, eller højreklik på
   filen og vælg **Open in Merge Editor**.
6. Sammenlign **Current** og **Incoming**. I netop dette eksempel er
   Current din aktive feature-branch og Incoming den hovedbranch, du fletter
   ind. Vælg eller kombinér ændringerne, og kontrollér **Result**. Ved fx en
   rebase kan siderne betyde noget andet.
7. Klik **Complete Merge** for filen. Gentag for alle konfliktfiler.
   Kontrollér hele resultatet og kør relevante tests.
8. Når alle konflikter er løst og staged, afsluttes selve merge-operationen
   med **Commit** i Source Control. Push derefter din branch, så den åbne pull
   request opdateres.

**Complete Merge** i editoren færdiggør den enkelte fil; den afslutter ikke
nødvendigvis hele Git-merge-operationen. Er du usikker på status, så kør
`git status` i terminalen.

Vil du afbryde en igangværende merge, kan du vælge **Git: Abort Merge**.
Det fjerner arbejdet med konfliktløsningen; kopiér eventuelle rettelser, du vil
beholde, først. Git kan muligvis ikke genskabe alle ikke-committede ændringer
fra før merge.

> **Screenshot: `11-merge-konflikt.png`**
> Vis en opdigtet konflikt med **Merge Changes** og merge-editorens
> **Incoming**, **Current** og **Result**. Vis ikke rigtige projektdata.

## 12. Fortryd sikkert

Vælg fremgangsmåde efter, hvor langt ændringen er nået:

| Situation | Hvad kan du gøre? |
| --- | --- |
| Ændringen er staged, men skal ikke med i næste commit | Klik **−** ved filen under **Staged Changes**. Indholdet bevares i arbejdsfilen. |
| En lokal, ikke-committet ændring skal kasseres | Gennemgå diffen, og vælg **Discard Changes** ved filen. Dette kan slette arbejde permanent – kontrollér filen først. |
| Et commit er delt med andre og skal fortrydes | Lav en **revert**, som opretter et nyt commit. Følg teamets proces, normalt på en ny branch med review og pull request. |
| En adgangskode eller et token er committet | Stop, kontakt den ansvarlige, og få hemmeligheden tilbagekaldt eller udskiftet. En ny commit, der fjerner teksten, fjerner den ikke fra historikken. |

Er du usikker på, om en fil indeholder arbejde, du skal bruge, så kassér den
ikke. Undgå at omskrive delt historik eller force-pushe uden en aftalt proces.

### Eksempel: revert af et almindeligt commit

Følgende fremgangsmåde gælder et almindeligt commit, der allerede er en del
af `main`. Kontrollér først, at den valgte ændring må fortrydes:

1. Kontrollér, at der ikke er ufærdige lokale ændringer. Opdatér `main`,
   og opret en ny branch som i afsnit 4.
2. Find det **almindelige commit**, der skal fortrydes, i Source Control Graph.
   Kontrollér ændringerne og kopiér commit-id'et. Er det et merge-commit,
   så stop: En revert af et merge-commit kræver valg af den forælder, der
   skal bevares.
3. Åbn terminalen i repositoryet, og erstat pladsholderen med id'et:

   ```powershell
   git revert --no-edit <commit-id>
   ```

4. Gennemgå det nye commit, og kør relevante tests. Push branchen, og opret en
   pull request til review. Den oprindelige ændring er stadig i historikken.
5. Hvis revert stopper med konflikt, så kontrollér `git status`, løs og stage
   alle konfliktfiler, og kør `git revert --continue`. For at afbryde den
   igangværende revert kan du bruge `git revert --abort`; arbejdet med
   konfliktløsningen går tabt.

Ved revert af et **merge-commit** skal du først identificere den korrekte
forælder og følge projektets proces. Se
[Git-dokumentationen om revert](https://git-scm.com/docs/git-revert).

> **Screenshot: `12-unstage-discard.png`**
> Vis forskellen på **Unstage Changes** og **Discard Changes** i Source
> Control på en opdigtet fil. Peg på advarslen før kassering; udfør ikke
> handlingen på en rigtig fil.

## 13. Typiske problemer

| Situation | Undersøg først |
| --- | --- |
| VS Code finder ikke Git | Virker `git --version` i terminalen? Er Git installeret? Genstart evt. VS Code efter installation. |
| Clone, pull eller push giver adgangsfejl | Kontrollér adresse, autentifikation og adgang til repositoryet. Følg organisationens loginmetode, og kontakt repositoryets administrator, hvis du mangler rettigheder. Del ikke tokens. |
| Du kan ikke skifte branch | Undersøg Source Control og `git status` for lokale ændringer, der kan blive overskrevet. Gennemgå og commit dem på den rigtige branch, før du skifter. |
| Push afvises | Læs fejlbeskeden. Er fjernbranchen ændret, så fetch og gennemgå ændringerne, før du integrerer dem efter projektets arbejdsgang. |
| Der er konflikt | Åbn **Merge Changes**, undersøg begge sider, og følg afsnit 11 for merge. Ved rebase skal rebase-operationen fortsættes eller afbrydes særskilt; se [VS Codes konfliktvejledning](https://code.visualstudio.com/docs/sourcecontrol/merge-conflicts). |
| En fil mangler i Changes | Er filen gemt, ignoreret af Git eller placeret uden for repositoryet? Kontrollér også, at det rigtige repository er åbent. |

## Hurtigt opslag

| Jeg vil ... | I VS Code |
| --- | --- |
| Åbne Git-panelet | `Ctrl+Shift+G` |
| Finde en Git-kommando | `Ctrl+Shift+P` → skriv `Git:` |
| Se eller skifte branch | Klik på branchnavnet i statuslinjen |
| Se en ændring | Klik på filen under **Changes** |
| Vælge en fil til commit | **+** ved filen |
| Fjerne en fil fra staging | **−** ved filen |
| Gemme de valgte ændringer lokalt | Skriv besked → **Commit** |
| Hente uden at integrere | **Git: Fetch** |
| Hente og integrere | **Git: Pull** |
| Sende commits | **Publish Branch** første gang, ellers **Git: Push** |
| Få ændringen gennemgået og flettet | Opret en pull request på Bitbucket |

### Videre læsning

- [VS Code: Source control](https://code.visualstudio.com/docs/sourcecontrol/overview)
- [VS Code: Resolve merge conflicts](https://code.visualstudio.com/docs/sourcecontrol/merge-conflicts)
- [Bitbucket: Create a pull request](https://support.atlassian.com/bitbucket-cloud/docs/create-a-pull-request/)

<div style="break-before: page; page-break-before: always;"></div>

## Git og GitHub – cheat sheet

**Git** holder styr på ændringer og historik. **GitHub** og **Bitbucket** er
platforme til at dele repositories og samarbejde. `main`, `origin` og
`min-branch` er eksempler; brug projektets faktiske navne.

### Det daglige flow

```text
Opdatér main → opret branch → ændr → stage → commit → push
             → pull request → review → merge → opdatér main
```

| Opgave | VS Code | Terminal |
| --- | --- | --- |
| Klon eksisterende repo | **Git: Clone** | `git clone <adresse>` |
| Se branch og ændringer | **Source Control** | `git status` |
| Skift til main | Klik på branchnavn → `main` | `git switch main` |
| Hent nyt til aktiv branch | **Git: Pull** | `git pull` |
| Opret og skift branch | **Create new branch...** | `git switch -c min-branch` |
| Se ændringer | Klik på en fil under **Changes** | `git --no-pager diff` |
| Vælg fil til commit | **+** ved filen | `git add <fil>` |
| Se valgte ændringer | Klik på fil under **Staged Changes** | `git --no-pager diff --staged` |
| Gem et lokalt commit | Besked → **Commit** | `git commit -m "Beskriv ændringen"` |
| Del ny branch | **Publish Branch** | `git push -u origin min-branch` |
| Send nye commits | **Git: Push** | `git push` |
| Se historik | **Source Control Graph** | `git --no-pager log --oneline -5` |

Erstat `<adresse>` og `<fil>` med de faktiske værdier uden vinkelparenteser.
Kør kommandoerne i repositoryets terminal; ved kloning vælges først en mappe
til kopien. Gem filer før staging.

### Samarbejde og fejlsøgning

- **Pull request:** Push branchen → opret PR på GitHub eller Bitbucket →
  vælg din branch som kilde og `main` som mål → review og merge.
- **Fetch** henter information uden at integrere; **pull** henter og integrerer;
  **push** sender commits. **Sync** udfører pull og derefter push.
- **Konflikt:** Åbn filen under **Merge Changes**, sammenlign begge sider,
  ret resultatet, stage alle filer, kør tests og afslut den igangværende
  operation. Ved en merge: commit og push bagefter.
- **Fortryd:** Unstage med **−** uden at miste ændringen. **Discard** kan
  slette arbejde. Et delt commit fortrydes normalt med **revert** på en ny
  branch. Merge-commits kræver valg af den forælder, der skal bevares.
- **Sikkerhed:** Commit aldrig hemmeligheder. Er en hemmelighed committet,
  kontakt den ansvarlige og få den udskiftet; historikken gemmer den stadig.

**Genveje:** `Ctrl+Shift+G` = Source Control · `Ctrl+Shift+P` = kommandopalet.
Er du i tvivl, så start med `git status`, og undersøg ændringerne, før du
kasserer arbejde eller omskriver delt historik.
