# Løsningsforslag: to små jobs

Begge jobs bruger den fælles funktion i `jobprojekt/faelles/postnumre.py`.
Projektet bruger kun Pythons standardbibliotek. Kør fra denne mappe:

```powershell
python -m jobprojekt.jobs.adresse_job
python -m jobprojekt.jobs.levering_job
python -m unittest discover -s tests
```

Se [løsningen i øvelsesvejledningen](../../../../slides/dag1/oevelsesvejledning.md).
