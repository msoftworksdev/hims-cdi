from hims_cdi import hims_cdi_eval
import pandas as pd
import numpy as np

def test_bootstrap():
    vals = np.array([0.2,0.5,0.7])
    ci = hims_cdi_eval.bootstrap_cis(vals, B=100)
    assert "mean" in ci and "ci_low" in ci and "ci_high" in ci
