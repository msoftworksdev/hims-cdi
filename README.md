# HIMS–CDI

Reference implementation of the HIMS–CDI scoring and evaluation framework.

## Features
- CDI computation with bootstrapped CIs
- Governance mapping and sensitivity analysis
- Multinomial Logistic Regression for threat prioritisation
- Baselines and ablation toggles
- Latency benchmarking
- Packaged for pip install

## Install
```bash
pip install .
# or from GitHub
pip install git+https://github.com/<your-org>/hims-cdi.git
```

## Usage
```bash
hims-cdi --data synthetic_hims_cdi_dataset.csv --output results.json
```

## Citation
Please cite the associated paper if you use this package.

## License
MIT
