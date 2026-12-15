# analiza-cinema — starter

Proiect de exersat, pe datele unui cinematograf. Exercițiile sunt în `resurse/exercitii-analiza-cinema.pdf`. Cele 16 funcții din fișă sunt în `analiza.py`, în ordinea ei, cu semnăturile tipate și corpul `pass`; `main.py` le importă deja pe toate.

Datele: `filme.csv` (11 filme) și `bilete.csv` (30 de bilete vândute). Un bilet are doar `film_id`; titlul și genul filmului se află din `filme.csv`.

**Windows (Git Bash, în terminalul din VS Code)**
```
py -3 -m venv .venv
source .venv/Scripts/activate
python main.py
```

Mediul virtual ține proiectul separat de restul calculatorului. Verificare: `which python` arată `.venv`; `python main.py` nu afișează nimic până nu scrii `print`-uri în `main()`.
