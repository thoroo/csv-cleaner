# CSV Cleaner

A desktop utility that extracts names and email addresses from a password-protected Excel membership list and saves them as a CSV.

## Run locally

Use Python 3 with Tkinter available, then run:

```sh
python -m pip install pandas openpyxl msoffcrypto-tool
python clean_csv.py
```

Select your `.xlsx` file and enter its password. The workbook should have names in column B and email addresses in column C. The app writes `<filename>_cleaned.csv` next to the workbook with the columns `email` and `name`. Running it again for the same workbook overwrites that CSV.
