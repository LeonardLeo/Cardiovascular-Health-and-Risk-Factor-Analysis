# Cardiovascular Health and Risk Factor Analysis

Blood pressure, body measurements and recorded lifestyle factors are examined together in an interactive cohort report. The analysis compares measured characteristics rather than attempting to predict cardiovascular disease: the supplied records contain no disease outcome or follow-up label.

![Cardiovascular cohort atlas showing the measured pressure and BMI distributions](docs/screenshots/measurements.jpg)

[Age-stratified cohort comparison](docs/screenshots/comparison.jpg) | [Source-data audit](docs/screenshots/quality.jpg) | [Mobile layout](docs/screenshots/mobile.jpg)

## Explore the report

Generate the self-contained HTML file with Python 3.10 or later. No Python packages or external services are required.

```bash
python Analysis.py
python -m unittest -v
```

Open `results/cardiovascular.html` in a browser. The report supports cohort filters, pressure and BMI distributions, comparison tables, age-stratified comparisons and a source-data audit. The age matrix holds other filters fixed while comparing within each age band; sparse cells are suppressed.

## What the records show

| Data quality measure | Count |
| --- | ---: |
| Cardiovascular records | 70,000 |
| Matched alcohol records | 56,903 |
| Missing alcohol records | 13,097 |
| Blood pressure pairs outside the analysis rules | 1,334 |
| BMI records outside the analysis rules | 44 |

Among the 68,666 valid pressure pairs, 34.3% meet the descriptive pressure marker. The mean BMI among 69,956 eligible records is 27.5 kg/m². The alcohol variable is unavailable for 18.7% of participants, so a comparison restricted to known alcohol values does not represent the entire dataset.

For the 50–59 age group, marker proportions are 30.3%, 48.7% and 53.7% across the three recorded cholesterol codes. The source codebook has not been verified, and the differences are descriptive rather than adjusted effects.

The [browser validation](https://github.com/LeonardLeo/Cardiovascular-Health-and-Risk-Factor-Analysis/actions/runs/48030830999) checks the offline report, filtering, comparison matrix, reset control and desktop/mobile widths using the original source data.

## Data and methodology

The cardiovascular base file is joined to the alcohol file using the participant ID. Duplicate IDs stop processing; unmatched alcohol records are retained as unknown. Age in days is converted to years, BMI is derived from height and weight, and implausible measurements are excluded only from the relevant calculation. The COVID-19 file is retained separately because it has no participant-level join key.

The pressure marker counts systolic readings of at least 140 mmHg or diastolic readings of at least 90 mmHg among valid paired readings. This is a descriptive cut-off, not a diagnosis. The report suppresses rates, means and distributions with fewer than 30 eligible observations. Gender and cholesterol are presented as recorded codes without assigning unsupported meanings.

The supplied data's provenance, licence and sampling method are unverified. Results describe these records only; associations do not establish causation or individual disease risk. The local report includes aggregate cells, not participant IDs or original rows; do not redistribute it without reviewing data-use rights and disclosure risk.
