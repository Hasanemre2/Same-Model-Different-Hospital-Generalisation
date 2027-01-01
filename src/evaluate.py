"""Models and performance measures used in every notebook.

Owner: Member C
"""

import numpy as np
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    brier_score_loss,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.tree import DecisionTreeClassifier

from src.data import make_preprocessor

SEED = 42


def get_models():
    """The ZeroR baseline and the five classifiers from Weeks 5 and 6."""
    return {
        "ZeroR": DummyClassifier(strategy="most_frequent"),
        "Decision tree": DecisionTreeClassifier(max_depth=3, random_state=SEED),
        "Naive Bayes": GaussianNB(),
        "k-NN (k=15)": KNeighborsClassifier(n_neighbors=15),
        "Logistic regression": LogisticRegression(max_iter=2000),
        "Random forest": RandomForestClassifier(n_estimators=300, random_state=SEED),
    }


def internal_proba(model, site_df, features, n_splits=10):
    """Internal validation: out-of-fold P(disease) inside one hospital.

    Every patient is predicted by a model that never saw that patient. The
    preparation is inside the pipeline, so it is learned on the training folds.
    """
    # Switzerland has only 8 healthy patients: 10 folds are impossible there.
    if site_df["y"].value_counts().min() < n_splits:
        n_splits = 5
    cv = StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=SEED)
    pipe = make_pipeline(make_preprocessor(features), model)
    proba = cross_val_predict(
        pipe, site_df[features], site_df["y"], cv=cv, method="predict_proba"
    )
    return proba[:, 1]


def external_proba(model, train_df, test_df, features):
    """External validation: fit on train_df, return P(disease) for test_df."""
    pipe = make_pipeline(make_preprocessor(features), model)
    pipe.fit(train_df[features], train_df["y"])
    return pipe.predict_proba(test_df[features])[:, 1]


def metrics(y, p, threshold=0.5):
    """All measures from Weeks 5 and 7 for true classes y and probabilities p."""
    y = np.asarray(y)
    p = np.asarray(p)
    pred = (p >= threshold).astype(int)
    tn, fp, fn, tp = confusion_matrix(y, pred, labels=[0, 1]).ravel()
    return {
        "auc": float(roc_auc_score(y, p)),
        "sens": recall_score(y, pred),
        "spec": recall_score(y, pred, pos_label=0),
        # ZeroR can predict no positives at all; its precision is then set to 0.
        "ppv": precision_score(y, pred, zero_division=0),
        "f1": f1_score(y, pred, zero_division=0),
        "acc": accuracy_score(y, pred),
        "brier": float(brier_score_loss(y, p)),
        "tn": int(tn),
        "fp": int(fp),
        "fn": int(fn),
        "tp": int(tp),
    }


def bootstrap_auc(y, p, n_boot=1000, seed=SEED):
    """AUC in n_boot bootstrap samples (patients drawn with replacement)."""
    y = np.asarray(y)
    p = np.asarray(p)
    rng = np.random.default_rng(seed)
    aucs = []
    while len(aucs) < n_boot:
        rows = rng.integers(0, len(y), len(y))
        # AUC needs both classes, so skip a sample that contains only one.
        if y[rows].min() != y[rows].max():
            aucs.append(roc_auc_score(y[rows], p[rows]))
    return np.array(aucs)


def bootstrap_auc_ci(y, p, n_boot=1000, seed=SEED):
    """95% bootstrap confidence interval of the AUC, as (low, high)."""
    low, high = np.percentile(bootstrap_auc(y, p, n_boot, seed), [2.5, 97.5])
    return low, high
