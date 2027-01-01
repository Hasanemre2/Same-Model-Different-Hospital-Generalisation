# Same Model, Different Hospital: Generalisation

**Course:** SE309 AI and Data Science for Innovation in Health Science · Fall 2026–27
**Topic code:** SE309-28 · **Working as:** Group (3 members)
**Agreed extra feature(s):** not applicable (group of 3: the listed extension is included)

🎥 **Presentation video:** [WRITE THE GOOGLE DRIVE LINK HERE]

This README is the project report. Part 1 describes the repository, Part 2 is the report in the structure of a short paper.

# Part 1 · The repository

## Members

| Name | Student no. | GitHub username |
|---|---|---|
| [Member A] | [number] | [@username] |
| [Member B] | [number] | [@username] |
| Hasan Emre Ekmen | [number] | @Hasanemre2 |

## What the project does

A hospital that wants to use a prediction model needs to know whether it works for *its* patients. We trained models for
coronary heart disease at one hospital (Cleveland), tested them at three others (Hungary, Switzerland, Long Beach), measured
how much performance was lost, and explained why. The result is meant for people who decide whether a model from another
hospital should be adopted. The project delivers the experiments, an explanation of the loss, and recommendations for external
validation.

- With all 13 inputs, the model looked best at home (AUC 0.91) but found only **51%** of the sick patients at Long
  Beach. A simpler model with 8 inputs was slightly worse at home (0.88) and found **85%** there.
- The main reason is **missing data**. Copying only the missing values of Long Beach into the Cleveland patients cut
  the sensitivity of the 13-input model from 0.79 to 0.42.
- A different **mix of patients** explains a little more than a third of the AUC loss of the 8-input model at Long Beach.
- **Training on several hospitals** gave no useful gain in AUC, but it repaired the sensitivity of the 13-input model.

> This is a course project on public data. The models must not be used for diagnosis or treatment decisions.

## How to install and run

*Member B writes this section.*

## Example output

*Member B writes this section.*

## Data

*Member A writes this section.*

## Folder structure

```text
├── README.md                 this report
├── requirements.txt          Python packages
├── data/
│   ├── heart_disease_uci.csv the dataset
│   └── README.md             source, licence, columns
├── src/
│   ├── data.py               loading, cleaning, preparation, copying missing values
│   ├── evaluate.py           models, validation, measures
│   └── shift.py              case-mix weights, pooling
├── notebooks/
│   ├── project.ipynb         main notebook (course template)
│   └── 01 ... 06             full analysis behind each section
├── figures/                  charts used in this report
├── docs/decisions.md         decision log and use of AI tools
└── video.md                  link to the presentation video
```

## Who did what

[Check this section against the GitHub history before submitting. Change every line that is not exactly true.]

| Member | Main responsibilities | Main files / parts | Pull requests | Reviewed |
|---|---|---|---|---|
| [@username A] | Site description, missing values | notebooks 01 and 03, report 2, 5, 10 | [#, #, #] | [#, #] |
| [@username B] | Performance drop, subgroups, calibration | notebooks 02 and 06, report 3, 4, 7, 11 | [#, #, #] | [#, #] |
| @Hasanemre2 | Project coordination, repository, dataset, shared code, case mix, pooled training, recommendations | `data/`, `src/`, `docs/`, notebooks 04 and 05, report 1, 6, 8, 9 | [#, #, #] | [#, #] |

- **[Member A]:** [2–4 sentences in your own words: what you did, what you changed or added yourself]
- **[Member B]:** [...]
- **Hasan Emre Ekmen:** [...]

The main notebook `project.ipynb` was written by all three members; Section 9 there lists the parts. Every member commits their own
work from their own GitHub account.

## External code, libraries and AI tools

*Member B writes this section.*

## Report and video

- **Report:** this README. The instructor replaced the separate report with the README.
- **Interim report:** cancelled by the instructor.
- **Presentation video:** [WRITE THE GOOGLE DRIVE LINK HERE]. Every member appears and presents their own part.

# Part 2 · The report

## 1. Question and background

A prediction model is usually tested on patients from the hospital where it was built. That is **internal
validation**. It does not answer the question a second hospital would ask: will it work here?

This is a real problem. Wong et al. (2021) tested a sepsis model that was running in hundreds of US hospitals. At
Michigan Medicine it reached an AUC of only 0.63 and missed two of every three sepsis patients. Only **external
validation**, on patients from another place, can show this before patients are harmed.

Our question: *how much performance does a heart-disease model trained at one hospital lose at three others, and how much
of the loss comes from missing values and from a different mix of patients?*

The dataset fits this question. Detrano et al. (1989) used patients from Budapest, Long Beach, Zurich and Basel to test
a probability model for coronary artery disease, so the data was part of an external validation study from the start.

## 2. Data note

*Member A writes this section.*

## 3. Methods

*Member B writes this section.*

## 4. Results: the performance drop

*Member B writes this section.*

## 5. Results: missing values

*Member A writes this section.*

## 6. Results: case mix

The group labelled "asymptomatic, male, 55 or older" describes 19% of the Cleveland patients, 43% of the Swiss and 52% of the Long Beach
patients. We re-weighted Cleveland to match each hospital.

| Features | Target | Cleveland | Re-weighted Cleveland | Real hospital | Explained by case mix |
|---|---|---|---|---|---|
| CORE | Switzerland | 0.88 | 0.84 | 0.75 | 0.04 of 0.12 |
| CORE | VA Long Beach | 0.88 | 0.82 | 0.74 | **0.05 of 0.14** |
| FULL | Switzerland | 0.91 | 0.89 | 0.75 | 0.02 of 0.16 |
| FULL | VA Long Beach | 0.91 | 0.88 | 0.70 | **0.03 of 0.21** |

![Case mix](figures/fig6_case_mix.png)

Case mix explains a little more than a third of the CORE drop at Long Beach, and about one sixth of the FULL drop.

It cannot explain everything, because **the same type of patient does not have the same risk everywhere**. Men aged 55+
with pain other than asymptomatic have the disease in 50% of the cases at Cleveland, 26% in Hungary, 65% at Long Beach and
77% in Switzerland. Something outside our columns also differs, possibly which patients were sent for angiography.

**A warning about combined data.** If the zeros are not cleaned, cholesterol correlates *negatively* with disease over all
hospitals (r = −0.23). Inside each hospital with data it is weakly positive (0.09 to 0.21). The zeros come from hospitals
with many sick patients, so the hospital is a confounder.

## 7. Results: threshold and calibration

*Member B writes this section.*

## 8. Results: pooled data against single hospitals

The test hospital was always left out completely.

| AUC, logistic regression | Cleveland | Hungary | Switzerland | VA Long Beach |
|---|---|---|---|---|
| CORE, best single hospital | 0.86 | 0.89 | 0.75 | 0.74 |
| CORE, worst single hospital | 0.72 | 0.80 | 0.71 | 0.68 |
| **CORE, pooled (other three)** | 0.87 | 0.88 | 0.73 | 0.75 |
| FULL, best single hospital | 0.86 | 0.90 | 0.75 | 0.76 |
| FULL, worst single hospital | 0.47 | 0.81 | 0.71 | 0.64 |
| **FULL, pooled (other three)** | 0.85 | 0.89 | 0.75 | 0.72 |

![Pooled and single training](figures/fig7_pooled_vs_single.png)

- **No useful gain in AUC.** Compared with the Cleveland model, the gain is at most 0.03, and five of the six confidence
  intervals contain 0.
- **Protection against a bad choice.** Pooling was never the worst option. Before the test, nobody knows which single
  hospital will work.
- **It repaired the FULL model.** At Long Beach the sensitivity rose from 0.51 to 0.84, while the specificity fell from 0.78
  to 0.49. The pooled model has seen patients without `ca` and `thal`.
- **Variety, not size.** With only 300 pooled patients, about the size of Cleveland, the sensitivity is still 0.80.

**The trap.** Ordinary 10-fold cross-validation on all 918 patients reports an AUC of 0.87 (CORE). That looks excellent,
but at Long Beach it is 0.75. The average hides the hospital where the model is weak, and it is not external validation.

## 9. Recommendations for external validation

1. **First check what is measured.** Compare the missing values of both hospitals before sending a model anywhere. A column
   that is empty at the new hospital should not be in the model. *(Section 5)*
2. **Compare a simple and a complete model.** The best model at home was not the best model elsewhere. *(Section 4)*
3. **Report more than AUC.** Our FULL model lost 0.21 in AUC at Long Beach, but what matters to patients is that it missed
   half of the sick ones. Report sensitivity, specificity and calibration too. *(Sections 4 and 7)*
4. **Collect enough patients of both classes.** A common rule of thumb is at least 100 with and 100 without the outcome, and
   more is often needed (Snell et al., 2021). Of our three test hospitals only Hungary reaches this; Switzerland has 8
   healthy patients. *(Section 4)*
5. **Describe the case mix next to the performance.** Otherwise a difficult patient group looks like a bad model, or an easy
   one like a good model. *(Section 6)*
6. **Leave whole hospitals out.** Random cross-validation on pooled data is not external validation. Report every hospital
   separately. *(Section 8)*
7. **Look at subgroups.** Our model found young patients, and possibly women, less often. *(Section 4)*
8. **Update before use.** Check calibration and threshold with local patients, and compare with the simple rule "test
   everybody". *(Section 7)*

## 10. Limitations and possible harms

*Member A writes this section.*

## 11. Conclusion

*Member B writes this section.*

## References

*Member A writes this section.*

