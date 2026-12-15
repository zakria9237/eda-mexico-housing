# Lab 3 — Exploratory Data Analysis of Mexico Housing Data

University project based on **Lab 3 (DS-Lab-13-EDA)**.
It analyses 1,736 house/apartment listings from Mexico: which states have
the most listings, how big the homes are, how prices are distributed, and
how many listings are houses vs apartments.

## Files

| File / folder | What it is |
|---|---|
| `main.py` | The complete project code (VS Code version of the Colab lab) |
| `data/mexico-real-estate-clean.csv` | The dataset (local copy, works offline) |
| `charts/` | The 6 chart images created by `main.py` (used in the report) |
| `Lab3_Project_Report.docx` | Editable project report (add your name/roll number) |
| `Lab3_Project_Report.pdf` | Same report as PDF |
| `requirements.txt` | Libraries needed |

## How to run and test in VS Code

1. Unzip the project and open the folder in VS Code
   (**File → Open Folder**).
2. Open the terminal in VS Code (**Terminal → New Terminal**).
3. Install the libraries (only needed the first time):

   ```
   pip install pandas matplotlib
   ```

4. Run the project:

   ```
   python main.py
   ```

   On some systems the command is `python3 main.py` or `py main.py`.

## How to know the test passed

At the end of the terminal output you must see:

```
df shape: (1736, 6)
...
TEST PASSED: dataset shape, columns and top state are correct.
```

Also check these expected values in the output:

- Top state: **Distrito Federal — 303 listings**
- Mean area: **170.26 m²**, median area: **156 m²**
- Mean price: **$115,331.98**, median price: **$99,262.13**
- 6 PNG images appear in the `charts` folder

If you see `TEST PASSED` and these numbers, the project is working
correctly on your computer.

## Common problems

- **`ModuleNotFoundError: No module named 'pandas'`** — run
  `pip install pandas matplotlib` in the same terminal, then run again.
- **`python` is not recognized** — try `py main.py` (Windows) or
  `python3 main.py`.
- **No charts appear on screen** — this is normal. The charts are saved
  as images in the `charts` folder instead of popping up.
- **No internet** — no problem. The dataset is already in the `data`
  folder, so the project runs offline.
