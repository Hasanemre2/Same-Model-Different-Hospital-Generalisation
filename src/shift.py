"""Tools for comparing patient mix and for pooling hospitals.

Owner: Member C
"""

import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score


def make_strata(df):
    """Put each patient in one of 8 groups.

    The group combines three yes/no questions that are answered for every
    patient at every hospital: asymptomatic chest pain? male? aged 55 or more?
    """
    pain = np.where(df["cp"] == "asymptomatic", "asymptomatic", "other pain")
    sex = np.where(df["sex"] == 1, "male", "female")
    age = np.where(df["age"] >= 55, "55+", "<55")
    return pd.Series(pain, index=df.index) + " | " + sex + " | " + age


def case_mix_weights(source_df, target_df):
    """One weight per source patient, so that the source looks like the target.

    weight = share of the patient's group in the target hospital
             / share of the same group in the source hospital

    A group that is common in the target but rare in the source counts more.
    """
    source_groups = make_strata(source_df)
    source_share = source_groups.value_counts(normalize=True)
    target_share = make_strata(target_df).value_counts(normalize=True)
    # A group that does not exist in the target gets weight 0.
    ratio = (target_share / source_share).fillna(0)
    return source_groups.map(ratio).to_numpy(dtype=float)


def weighted_metrics(y, p, w, threshold=0.5):
    """AUC, sensitivity, specificity and prevalence when patients have weights."""
    y = np.asarray(y)
    p = np.asarray(p)
    w = np.asarray(w)
    positive = p >= threshold
    sick = y == 1
    return {
        "auc": roc_auc_score(y, p, sample_weight=w),
        "sens": w[sick & positive].sum() / w[sick].sum(),
        "spec": w[~sick & ~positive].sum() / w[~sick].sum(),
        "prevalence": w[sick].sum() / w.sum(),
    }


def pool_sites(df, exclude, n=None, seed=42):
    """Training rows from every hospital except the one named in exclude.

    With n, draw about n patients, keeping each hospital's share of the pool.
    """
    pool = df[df["dataset"] != exclude]
    if n is None:
        return pool
    parts = [
        site.sample(n=round(n * len(site) / len(pool)), random_state=seed)
        for _, site in pool.groupby("dataset")
    ]
    return pd.concat(parts)
