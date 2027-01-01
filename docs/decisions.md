# Decision log

Every choice that could change a result is written here with its reason.

## Data

| # | Decision | Reason |
|---|---|---|
| 1 | Cholesterol 0 and resting blood pressure 0 become missing | Impossible in a living patient, so they are placeholders |
| 2 | Row `id` 304 moves from Cleveland to Hungary | `slope`, `ca` and `thal` are all empty, its age continues the age-sorted Hungarian rows, and UCI lists 303 Cleveland patients. Very likely, not proven |
| 3 | One copy of each duplicate row is removed (`id` 405/406 and 860/908) | Identical in every column except `id` |
| 4 | Negative `oldpeak` values (12 patients) are kept | Unusual, but not impossible |
| 5 | Statistical outliers are kept | The 1.5 x IQR rule finds unusual values, not errors |
| 6 | Target: `num` = 0 against `num` > 0 | Hungary only recorded 0 and 1, so the 0-4 scale cannot be compared |
| 7 | `id` and `dataset` are never model inputs | They would reveal the hospital |
| 7b | The chest pain labels stay as they are in the file | A 2026 preprint says the UCI labels are reversed. We cannot verify it, and the names do not affect the models |

## Modelling

| # | Decision | Reason |
|---|---|---|
| 8 | Cleveland is the main training hospital | Largest and most complete |
| 9 | Two feature sets: CORE (8 columns) and FULL (13 columns) | The five extra columns are mostly empty at some hospitals |
| 10 | Medians, most common values, means and SDs come from the training hospital only | Prevents leakage |
| 11 | Model chosen with Cleveland cross-validation only | Looking at the test hospitals first would be leakage |
| 12 | Main model: logistic regression | Highest AUC, lowest Brier score, easy to explain |
| 13 | AUC is always reported with sensitivity and specificity | Accuracy hides missed patients |
| 14 | 95% intervals from 1000 bootstrap samples, `random_state` 42 | Small hospitals, reproducible results |
| 15 | Subgroup results only for groups with at least 10 patients of the class | Smaller groups tell us nothing |
| 16 | Cost of a missed patient : false alarm = 3 : 1 | Assumption from the Week 7 lecture, not a clinical fact |

## Use of AI tools

| Date | Tool | Used for | Checked by |
|---|---|---|---|
| 25 Dec 2026 | Claude (Anthropic) | Project plan and work division | [names] |
| 1 Jan 2027 | Claude (Anthropic) | First version of the code, notebooks and README text; check against the course guidelines and templates | [names] |
