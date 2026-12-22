# electrode-lorentz-1t · Lookup and reuse

[简体中文](agent.md) · [README](../README.en.md) · [Pages](https://yuxuan6426.github.io/electrode-lorentz-1t/guide/?lang=en) · [JSON](../agent.json)

The calculator uses z as the electrode normal, α as the field’s polar angle and φ as its azimuth. Charge and velocity set the sign of the magnetic force. Two archived numerical models supply the data.

Run these from the repository root. Lookup reads task metadata and the selected file. It does not run the example commands. Python 3.9+

```sh
python src/reuse.py list
python src/reuse.py search force
python src/reuse.py show force
```

Read one JSON object on success (exit 0). Empty search results are valid. Invalid input or unknown IDs return 2. Missing or stale sources return 1. Errors go to stderr. Cite `source.path` and `source.line` from your checkout.

## force · Check magnetic force signs

Derive Fx, Fy and Fz. Which component flips when the charge changes?

```sh
python src/reuse.py show force
```

The sine term in Fig. 2 follows from v × B. Set +e, 100 m/s along +z, α=90° and φ=0°. [`src/science.py`](https://github.com/yuxuan6426/electrode-lorentz-1t/blob/main/src/science.py#L57)

Fx=Fz=0. Fy is about +1.6022×10⁻¹⁷ N and becomes negative for −e.


## table · Compare the two force tables

Recompute the four archived tables, give row counts and explain the zero-field ratio.

```sh
python src/reuse.py show table
```

Inspect the 12 columns in both force tables. Units are N, m/s and V/m. [`data/matlab_forces.csv`](https://github.com/yuxuan6426/electrode-lorentz-1t/blob/main/data/matlab_forces.csv#L1)

Each engine has 4,032 force, 161 screening, 1,806 trajectory and 2 ion records. A zero denominator gives infinity or an undefined ratio.

Verify at the root

```sh
python -S src/science.py
```


## debye · Check the Debye length

Trace temperature and concentration in the Debye length. Check the unit conversion.

```sh
python src/reuse.py show debye
```

Fig. 7 (05-screening) uses 298.15 K and 0.10 mol/L NaCl. Table distances in metres are reported in nanometres. [`src/science.py`](https://github.com/yuxuan6426/electrode-lorentz-1t/blob/main/src/science.py#L13)

Expect debye_nm near 0.960757.

Verify at the root

```sh
python -S src/science.py
```


## motion · Distinguish trajectories and drift

Explain blank electron drift angles and check the two ion angles at 90°.

```sh
python src/reuse.py show motion
```

Figs. 3 and 4 correspond to 06-free-trajectories and 07-ion-drift. The motion table separates gyroradius, period and drift angle. [`src/science.py`](https://github.com/yuxuan6426/electrode-lorentz-1t/blob/main/src/science.py#L96)

motion_scales.csv contains 9 records. A blank denotes a value outside the stated calculation.


## zero-field · Check tilt at zero electric field

Set the electric field to zero and compare results with and without magnetic force.

```sh
python src/reuse.py show zero-field
```

The angle to the normal axis ranges from 0° to 90°. [`atlas.js`](https://github.com/yuxuan6426/electrode-lorentz-1t/blob/main/atlas.js#L79)

A nonzero transverse force gives 90°. No net force means no angle.

## Scope and maintenance

Keep original tables and units intact. Distinguish recomputations, archived outputs and measurements. These predictions apply to the stated model. Collisions, diffusion and local fields affect ion motion. An instantaneous force alone cannot predict steady drift in solution.

Run python -S src/science.py and python -S -m unittest discover -s tests after a model change. Rebuild the HTML from the report template after edits.

Cite the report, figure, code version and data file. The repository supplies no standalone license. Check permission before redistributing figures or adaptations.
