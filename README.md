# Cardiovascular Health and Risk Factor Analysis

Blood pressure, body measurements and recorded lifestyle factors are examined together in an interactive cohort report. The analysis compares measured characteristics rather than attempting to predict cardiovascular disease: the supplied records contain no disease outcome or follow-up label.

## Explore the report

Generate the self-contained HTML file with Python 3.10 or later. No Python packages or external services are required.

```bash
python Analysis.py
python -m unittest -v
```

Open `results/cardiovascular.html` in a browser. The report supports cohort filters, pressure and BMI distributions, comparison tables and a source-data audit.

## Data and methodology

The cardiovascular base file is joined to the alcohol file using the participant ID. Duplicate IDs stop processing; unmatched alcohol records are retained as unknown. Age in days is converted to years, BMI is derived from height and weight, and implausible measurements are excluded only from the relevant calculation. The COVID-19 file is retained separately because it has no participant-level join key.

The pressure marker counts systolic readings of at least 140 mmHg or diastolic readings of at least 90 mmHg among valid paired readings. This is a descriptive cut-off, not a diagnosis. The report suppresses rates, means and distributions with fewer than 30 eligible observations. Gender and cholesterol are presented as recorded codes without assigning unsupported meanings.

The supplied data's provenance, licence and sampling method are unverified. Results describe these records only; associations do not establish causation or individual disease risk. The local report includes aggregate cells, not participant IDs or original rows; do not redistribute it without reviewing data-use rights and disclosure risk.
