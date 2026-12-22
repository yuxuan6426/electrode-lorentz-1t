[简体中文](README.md) · [Interactive guide](https://yuxuan6426.github.io/electrode-lorentz-1t/guide/?lang=en) · [Source lookup](docs/agent.en.md) · [Agent](AGENTS.md)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/reuse/cover-en-dark.svg">
  <img src="docs/reuse/cover-en-light.svg" width="100%" alt="Forces at an electrode · q = +e    v × B → +y">
</picture>

# Find the direction of the force

Move a singly charged particle along the electrode normal. Rotate a 1 T field and reverse the charge to see which force component changes sign.

**[Rotate the 1 T field](https://yuxuan6426.github.io/electrode-lorentz-1t/guide/?lang=en#turn)** with a particle moving at 100 m/s along +z and azimuth 0°. Turning the field from normal to tangential increases the force on +e along +y. Switch to −e to reverse it. Send the case to the calculator to check the vector, force ratio and tilt.

[Compare the source rows](https://yuxuan6426.github.io/electrode-lorentz-1t/guide/?lang=en#evidence) in the MATLAB and Wolfram CSV files. Only seven polar angles are tabulated. The [gh-pages branch](https://github.com/yuxuan6426/electrode-lorentz-1t/tree/gh-pages) hosts the experiment. The original report and calculator also work offline. Confirm rights before redistributing the figures and data.

## Ask an agent

> Use a checkout of https://github.com/yuxuan6426/electrode-lorentz-1t. For a new clone use a permanent `D:/Projects/electrode-lorentz-1t` or `~/Projects/electrode-lorentz-1t`. Read AGENTS.md, preserve local changes and run `python src/reuse.py show force` at the root. Derive Fx, Fy and Fz. Which component flips when the charge changes? Cite the command and source lines. Identify anything unverified. Keep original tables and units intact. Distinguish recomputations, archived outputs and measurements.

Local lookup requires Python 3.9+ and works offline.

```sh
python src/reuse.py list
python src/reuse.py show force
```

Fx=Fz=0. Fy is about +1.6022×10⁻¹⁷ N and becomes negative for −e. [Inspect source](https://github.com/yuxuan6426/electrode-lorentz-1t/blob/main/src/science.py#L57)

[agent.json](agent.json) · [llms.txt](llms.txt) · [llms-full.txt](llms-full.txt) · [Tasks and checks](docs/agent.en.md)

## Where to start

### Check magnetic force signs

The sine term in Fig. 2 follows from v × B. Set +e, 100 m/s along +z, α=90° and φ=0°. [`src/science.py`](https://github.com/yuxuan6426/electrode-lorentz-1t/blob/main/src/science.py#L57)

### Compare the two force tables

Inspect the 12 columns in both force tables. Units are N, m/s and V/m. [`data/matlab_forces.csv`](https://github.com/yuxuan6426/electrode-lorentz-1t/blob/main/data/matlab_forces.csv#L1)

### Check the Debye length

Fig. 7 (05-screening) uses 298.15 K and 0.10 mol/L NaCl. Table distances in metres are reported in nanometres. [`src/science.py`](https://github.com/yuxuan6426/electrode-lorentz-1t/blob/main/src/science.py#L13)

### Distinguish trajectories and drift

Figs. 3 and 4 correspond to 06-free-trajectories and 07-ion-drift. The motion table separates gyroradius, period and drift angle. [`src/science.py`](https://github.com/yuxuan6426/electrode-lorentz-1t/blob/main/src/science.py#L96)

### Check tilt at zero electric field

The angle to the normal axis ranges from 0° to 90°. [`atlas.js`](https://github.com/yuxuan6426/electrode-lorentz-1t/blob/main/atlas.js#L79)

The calculator uses z as the electrode normal, α as the field’s polar angle and φ as its azimuth. Charge and velocity set the sign of the magnetic force. Two archived numerical models supply the data.

These predictions apply to the stated model. Collisions, diffusion and local fields affect ion motion. An instantaneous force alone cannot predict steady drift in solution.

Cite the report, figure, code version and data file. The repository supplies no standalone license. Check permission before redistributing figures or adaptations.
