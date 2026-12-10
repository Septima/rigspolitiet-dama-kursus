# To små jobs

Dette er et lille undervisningsprojekt med to selvstændige jobs, der læser
hver sin fil. Projektet bruger kun Pythons standardbibliotek og hverken dlt
eller en database. Data er opdigtede.

Åbn **denne mappe** i VS Code, og kør fra denne mappe:

```powershell
python -m jobprojekt.jobs.adresse_job
python -m jobprojekt.jobs.levering_job
python -m unittest discover -s tests
```

Læs opgaven i [øvelsesvejledningen](../../../../slides/dag1/oevelsesvejledning.md).
