"""Recompute the reference model and verify the archived tables with standard-library Python."""
import csv
import json
from itertools import product, zip_longest
from math import atan, cos, degrees, exp, inf, isclose, isnan, nan, pi, radians, sin, sqrt, tau
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
E = 1.602176634e-19
KT = 1.380649e-23 * 298.15
EPSILON = 78.3 * 8.8541878128e-12
DEBYE = sqrt(EPSILON * KT / (2 * E**2 * 100 * 6.02214076e23))
AMU = 1.66053906660e-27
SPECIES = (
    ("electron_1eV", -1, 9.1093837139e-31, None),
    ("Na_plus", 1, 22.98976928 * AMU, 1.33e-9),
    ("Cl_minus", -1, 35.45 * AMU, 2.03e-9),
)
FORCE_HEADER = ("charge_e", "incidence", "alpha_deg", "phi_deg", "speed_m_s", "Ez_V_m",
                "FBx_N", "FBy_N", "FBz_N", "FB_N", "FEz_N", "ratio")
LOCAL_HEADER = ("species", "charge_e", "neighbor_charge_e", "B_T", "alpha_deg", "phi_deg",
                "vz_m_s", "z_m", "neighbor_dy_m", "FB_y_N", "FE_mean_z_N", "FE_pair_y_N",
                "FE_boundary_z_N", "FE_diffuse_z_N")
SCALE_HEADER = ("species", "alpha_deg", "v_m_s", "FB_N", "aB_m_s2", "gyro_radius_m",
                "gyro_period_s", "drift_deflection_deg")


def trig(angle):
    if angle % 90 == 0:
        return ((0, 1), (1, 0), (0, -1), (-1, 0))[int(angle // 90) % 4]
    return sin(radians(angle)), cos(radians(angle))


def mean_force(z_over_debye):
    return E * 0.005 / DEBYE * exp(-z_over_debye)


def pair_force(r_over_debye):
    r = r_over_debye * DEBYE
    return E**2 / (4*pi*EPSILON*r**2) * exp(-r_over_debye) * (1+r_over_debye)


def speed_for(mass, diffusion):
    return sqrt(2*E/mass) if diffusion is None else sqrt(KT/mass)


def forces():
    speeds = (0, 1e-3, 1, 100, speed_for(SPECIES[0][2], None), 1e6)
    for q, incidence, alpha, phi, speed, ez in product(
        (-1, 1), (-1, 1), (0, 30, 45, 60, 90, 135, 180),
        (0, 90, 180, 270), speeds, (-1e6, 0, 1e5, 1e6, 1e7, 1e8)
    ):
        sin_alpha, _ = trig(alpha)
        sin_phi, cos_phi = trig(phi)
        mag = E*speed*sin_alpha
        signed = q*incidence*mag
        ratio = mag/(E*abs(ez)) if ez else (inf if mag else nan)
        yield q, incidence, alpha, phi, speed, ez, -signed*sin_phi, signed*cos_phi, 0, mag, q*E*ez, ratio


def screening():
    for i in range(161):
        u = i * 0.05
        mean = mean_force(u)
        yield u, u*DEBYE, mean/E, mean, (u+1)*DEBYE, pair_force(u+1)


def trajectory():
    for q, alpha in product((-1, 1), (0, 45, 90)):
        b_x, b_z = trig(alpha)
        for i in range(301):
            phase = tau*i/300
            # Integrate v_x and v_z from the parallel and rotating velocity components.
            drift = phase-sin(phase)
            yield (q, alpha, phase, b_z*b_x*drift, q*b_x*(1-cos(phase)),
                   sin(phase)+b_z**2*drift)


def ions():
    for _, q, mass, diffusion in SPECIES[1:]:
        mu = E*diffusion/KT
        yield q, diffusion, mu, sqrt(KT/mass), mu/(1+mu**2)


def local_comparison():
    """At z=λD, with the neighbor at +λD along y and B in the xz plane."""
    for (name, q, mass, diffusion), neighbor, alpha in product(SPECIES, (-1, 1), range(0, 181, 5)):
        speed = speed_for(mass, diffusion)
        boundary = q*mean_force(0)
        mean = q*mean_force(1)
        yield (name, q, neighbor, 1, alpha, 0, speed, DEBYE, DEBYE,
               q*E*speed*trig(alpha)[0], mean, -q*neighbor*pair_force(1), boundary, mean-boundary)


def motion_scales():
    for (name, _, mass, diffusion), alpha in product(SPECIES, (0, 45, 90)):
        speed = speed_for(mass, diffusion)
        speed_perp = speed*trig(alpha)[0]
        omega = E/mass
        # The last column is for the tangential 1 T aqueous drift model only.
        tilt = degrees(atan(E*diffusion/KT)) if diffusion is not None and alpha == 90 else ""
        yield name, alpha, speed, E*speed_perp, omega*speed_perp, speed_perp/omega, tau/omega, tilt


def compare(path, reference, absolute, header=None):
    count = 0
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream)
        if header is not None and tuple(next(reader, ())) != header:
            raise ValueError(f"{path.name}: unexpected column names")
        for count, (row, expected) in enumerate(zip_longest(reader, reference), 1):
            if row is None or expected is None or len(row) != len(expected):
                raise ValueError(f"{path.name}: unexpected shape at record {count}")
            if len(absolute) != len(expected):
                raise ValueError(f"{path.name}: tolerance count differs at record {count}")
            for col, (observed, target, tolerance) in enumerate(zip(row, expected, absolute), 1):
                if isinstance(target, str):
                    matches = observed == target
                else:
                    try:
                        value = float(observed)
                    except ValueError as exc:
                        raise ValueError(
                            f"{path.name}: record {count}, column {col}: invalid number"
                        ) from exc
                    matches = (isnan(value) and isnan(target)) or isclose(
                        value, target, rel_tol=2e-9, abs_tol=tolerance
                    )
                if not matches:
                    raise ValueError(f"{path.name}: record {count}, column {col}: {observed} != {target}")
    if not count:
        raise ValueError(f"{path.name}: empty table")
    return count


SUPPLEMENTS = (
    ("local_force_comparison", local_comparison, LOCAL_HEADER),
    ("motion_scales", motion_scales, SCALE_HEADER),
)


def main():
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-supplements", action="store_true", help="Rebuild the two derived CSVs and receipt.")
    args = parser.parse_args()
    specifications = (
        ("forces", forces, (0,)*6 + (1e-30,)*5 + (1e-18,), FORCE_HEADER),
        ("screening", screening, (1e-14, 1e-22, 0, 0, 1e-22, 0), None),
        ("trajectory", trajectory, (0, 0, 1e-14, 2e-13, 2e-13, 2e-13), None),
        ("ions", ions, (0,)*5, None),
    )
    counts = {}
    for engine in ("matlab", "wolfram"):
        counts[engine] = {
            name: compare(DATA/f"{engine}_{name}.csv", reference(), tolerances, header)
            for name, reference, tolerances, header in specifications
        }
    derived = {}
    for name, reference, header in SUPPLEMENTS:
        path = DATA/f"{name}.csv"
        if args.write_supplements:
            with path.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.writer(stream, lineterminator="\n")
                writer.writerow(header)
                writer.writerows(reference())
        derived[name] = compare(path, reference(), (0,)*len(header), header)
    receipt = {"method": "Python standard-library evaluation against both archived engines",
               "rows_by_engine": counts, "supplement_rows": derived, "debye_nm": DEBYE*1e9}
    if args.write_supplements:
        (DATA/"portable-verification.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(receipt, indent=2))


if __name__ == "__main__":
    main()
