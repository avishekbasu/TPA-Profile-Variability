# TPA Profile Variability

Code accompanying the paper:

> **The Thousand-Pulsar-Array programme on MeerKAT – XXI. Magnetosphere switching phenomena across 500 young pulsars**
> A. Basu, P. Weltevrede, et al., *MNRAS* (submitted)

These scripts load the folded, aligned and stacked MeerKAT Thousand-Pulsar-Array (TPA) pulse profiles, resample them onto a daily MJD grid, and produce **difference maps** that show long-term pulse-profile evolution.

## Contents

| File | Description |
|---|---|
| `profilevaribility_plib.py` | Library of helper functions (`LoadStack`, `ResampleStack`, `get_diffmap`) |
| `profilevaribility_panalysis.py` | Worked example for PSR J1830−1059 |
| `requirements.txt` | Python dependencies |

## Installation

```bash
git clone https://github.com/avishekbasu/tpa-profile-variability.git
cd tpa-profile-variability
pip install -r requirements.txt
```

Requires Python 3 with `numpy` and `matplotlib`.

## Data

The example expects the following layout:

```
public_numpy_data/J1830-1059.folded_aligned_stacked.npy
obsinfo_files/J1830-1059.obsinfo.txt
```

- **`*.folded_aligned_stacked.npy`**: pulse stack with shape `(n_epochs, n_stokes, n_chan, n_bins)`, with Stokes parameters ordered I, Q, U, V.
- **`*.obsinfo.txt`**: observation information, one header line, with the MJD of each epoch in the second column.

## Usage

Run the example:

```bash
python profilevaribility_panalysis.py
```

Or use the functions directly:

```python
import numpy as np
import profilevaribility_plib as plib

stack = plib.LoadStack("public_numpy_data/J1830-1059.folded_aligned_stacked.npy", stokes='I')
mjds = np.loadtxt("obsinfo_files/J1830-1059.obsinfo.txt", dtype=str, skiprows=1)[:, 1].astype(float)

mjd_daily, stack_daily = plib.ResampleStack(stack, mjds)
diffmap = plib.get_diffmap(stack_daily, subtract='median')
```

### Functions

- **`LoadStack(datafile, stokes='all')`**: loads a stack; `stokes` is one of `'all'`, `'I'`, `'Q'`, `'U'`, `'V'`.
- **`ResampleStack(stack2d, mjds)`**: resamples a 2D stack onto a daily MJD grid using the nearest observed profile. Returns `(mjd_daily, stack_daily)`.
- **`get_diffmap(stack2d, subtract='median')`**: subtracts the median (or `'mean'`) profile from every epoch.

## Citation

If you use this code, please cite the paper above (full reference to be added on publication).
