# Data

`heart_disease_uci.csv`: 920 patients, 16 columns, four hospitals.

## Source and licence

- Original data: Janosi, A., Steinbrunn, W., Pfisterer, M., & Detrano, R. (1989). *Heart Disease* [Dataset].
  UCI Machine Learning Repository. https://doi.org/10.24432/C52P4X
- Licence of the UCI dataset: Creative Commons Attribution 4.0 International (CC BY 4.0)
- Our file combines the four hospitals in one table. We downloaded it from: https://www.kaggle.com/datasets/redwankarimsony/heart-disease-data?resource=download
4th December 2026

The data is public and contains no names or other direct identifiers.

## Columns

| Column | Meaning | Type |
|---|---|---|
| `id` | Row number in this file | not used in any model |
| `age` | Age in years | numeric |
| `sex` | Male / Female | binary |
| `dataset` | Hospital: Cleveland, Hungary, Switzerland, VA Long Beach | not used in any model |
| `cp` | Chest pain type: typical angina, atypical angina, non-anginal, asymptomatic | nominal |
| `trestbps` | Resting blood pressure on admission (mm Hg) | numeric |
| `chol` | Serum cholesterol (mg/dL) | numeric |
| `fbs` | Fasting blood sugar above 120 mg/dL | binary |
| `restecg` | Resting ECG: normal, ST-T abnormality, LV hypertrophy | nominal |
| `thalch` | Maximum heart rate reached | numeric |
| `exang` | Angina during exercise | binary |
| `oldpeak` | ST depression during exercise compared with rest | numeric |
| `slope` | Slope of the ST segment at peak exercise | nominal |
| `ca` | Number of major vessels (0-3) coloured by fluoroscopy | numeric |
| `thal` | Thallium test: normal, fixed defect, reversible defect | nominal |
| `num` | Diagnosis, 0 = no disease, 1-4 = disease | target, used as 0 against 1-4 |
