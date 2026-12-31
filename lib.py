"""
lib.py - Brake Check statistics helpers. Copied unchanged from legacy db_crumbs/screen_lib.py (partial_r, pval) so that
brake_check/ has no import path into the archive.

partial_r(F, Y, Z): rank partial correlation of Y with each column of F given covariates Z.
  Ranks are taken within the complete-case set of each feature. Binary Z columns (dummies) enter as is, others ranked.
  Returns r, n, df per feature column. Needs n >= 12.
pval(r, df): two-sided t-test p for a correlation with df degrees of freedom.
"""
import numpy as np
from scipy.stats import rankdata, t as tdist


def partial_r(F, Y, Z):
    """F: (n, p) features with NaN; Y: (n,) outcome with NaN; Z: (n, q) covariates with NaN (no intercept).
    Rank partial correlation (ranks within the complete-case set of each feature) of Y with every column.
    Returns r (p,), n (p,), df (p,)."""
    n_all, p = F.shape
    r = np.full(p, np.nan); nn = np.zeros(p, int); dfs = np.zeros(p, int)
    okb = ~np.isnan(Y) & ~np.isnan(Z).any(1)
    fm = ~np.isnan(F) & okb[:, None]
    pats = {}
    for j in range(p):
        pats.setdefault(fm[:, j].tobytes(), []).append(j)
    for key, js in pats.items():
        msk = fm[:, js[0]]
        n = msk.sum()
        if n < 12:
            continue
        Zs = Z[msk]
        cols = [np.ones(n)]
        for c in range(Zs.shape[1]):
            v = Zs[:, c]
            if np.unique(v).size <= 2:      # dummy
                if v.std() > 0:
                    cols.append(v)
            else:
                cols.append(rankdata(v))
        X = np.column_stack(cols)
        q = X.shape[1] - 1
        H = X @ np.linalg.pinv(X)
        ry = rankdata(Y[msk]); ey = ry - H @ ry
        RF = np.apply_along_axis(rankdata, 0, F[np.ix_(msk, js)])
        EF = RF - H @ RF
        num = EF.T @ ey
        den = np.sqrt((EF ** 2).sum(0) * (ey ** 2).sum())
        with np.errstate(invalid="ignore", divide="ignore"):
            r[js] = num / den
        nn[js] = n; dfs[js] = n - 2 - q
    return r, nn, dfs


def pval(r, df):
    with np.errstate(invalid="ignore", divide="ignore"):
        t = r * np.sqrt(df / (1 - r ** 2))
        return 2 * tdist.sf(np.abs(t), df)
