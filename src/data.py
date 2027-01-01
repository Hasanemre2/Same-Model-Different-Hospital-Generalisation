"""Loading, cleaning and preparing the UCI heart-disease data.

Owner: Member C

Every notebook imports from this file, so the whole project uses exactly the
same patients and the same preparation steps.
"""

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

# The four hospitals, always shown in this order.
SITES = ["Cleveland", "Hungary", "Switzerland", "VA Long Beach"]

# CORE: eight columns that are mostly recorded at every hospital.
CORE = ["age", "sex", "cp", "trestbps", "restecg", "thalch", "exang", "oldpeak"]

# FULL: all 13 inputs. The five extra columns are almost empty at some hospitals.
FULL = CORE + ["chol", "fbs", "slope", "ca", "thal"]

# Nominal columns and their possible values (Week 4: one-hot encoding).
CATEGORIES = {
    "cp": ["typical angina", "atypical angina", "non-anginal", "asymptomatic"],
    "restecg": ["normal", "st-t abnormality", "lv hypertrophy"],
    "slope": ["upsloping", "flat", "downsloping"],
    "thal": ["normal", "fixed defect", "reversable defect"],
}


def load_raw(path="data/heart_disease_uci.csv"):
    """Read the CSV file exactly as it was downloaded (920 rows)."""
    return pd.read_csv(path)


def clean(df):
    """Apply the cleaning rules in docs/decisions.md and add the target column y.

    These rules use domain knowledge only. No mean or median is learned here,
    so it is safe to apply them before splitting the data (Week 4, slide 2.6).
    """
    df = df.copy()

    # Rule 1: row id 304 is labelled Cleveland, but it has the Hungarian pattern
    # (slope, ca and thal all empty), so we move it to Hungary.
    df.loc[df["id"] == 304, "dataset"] = "Hungary"

    # Rule 2: a cholesterol or blood pressure of 0 is impossible in a living
    # patient. It is a placeholder for "not measured".
    for col in ["chol", "trestbps"]:
        df[col] = df[col].replace(0, np.nan)

    # Rule 3: remove rows that are identical in every column except id.
    all_but_id = [c for c in df.columns if c != "id"]
    df = df.drop_duplicates(subset=all_but_id)

    # Rule 4: the target. num is 0 for no disease and 1-4 for disease.
    df["y"] = (df["num"] > 0).astype(int)

    # Rule 5: store the binary columns as 0/1. Missing values stay missing.
    df["sex"] = df["sex"].map({"Male": 1.0, "Female": 0.0}).astype(float)
    for col in ["fbs", "exang"]:
        df[col] = df[col].map({True: 1.0, False: 0.0}).astype(float)

    return df.reset_index(drop=True)


def make_preprocessor(features):
    """Return the (unfitted) preparation step for the given columns.

    Numbers and 0/1 columns: fill gaps with the median, then z-score.
    Nominal columns: fill gaps with the most common value, then one-hot encode.

    The medians, means and SDs are learned when the pipeline is fitted, so they
    always come from the training hospital and never from the test hospital.
    """
    nominal = [c for c in features if c in CATEGORIES]
    numeric = [c for c in features if c not in CATEGORIES]

    numeric_steps = make_pipeline(
        # keep_empty_features: Switzerland has no cholesterol at all. Without
        # this option the whole column would disappear.
        SimpleImputer(strategy="median", keep_empty_features=True),
        StandardScaler(),
    )
    nominal_steps = make_pipeline(
        SimpleImputer(strategy="most_frequent", keep_empty_features=True),
        OneHotEncoder(
            categories=[CATEGORIES[c] for c in nominal],
            handle_unknown="ignore",
            sparse_output=False,
        ),
    )
    return ColumnTransformer(
        [("numeric", numeric_steps, numeric), ("nominal", nominal_steps, nominal)]
    )


def copy_missing_pattern(patients, target, features, rng):
    """Blank the cells of patients the way they are blank at the target hospital.

    For each patient we draw one random patient from the target hospital. Every
    column that is missing for that person becomes missing here too. Using whole
    patterns keeps gaps together that belong together (for example, all the
    exercise-test columns).
    """
    drawn = rng.integers(0, len(target), len(patients))
    gaps = target[features].isna().to_numpy()[drawn]
    return patients[features].mask(gaps)
