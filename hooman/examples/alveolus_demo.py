"""
Writes two CSVs for quick plotting:
- no_flow_pb.csv: numeric vs analytic Pb(t) under constant PA
- with_flow_profile.csv: spatial Pb along capillary (plug-flow exact profile)
"""
import csv
from pathlib import Path
from hooman.entities import Alveolus, Capillary
from hooman.systems import time_constant_s, pb_analytic, step_numeric, capillary_with_flow_profile, pb_out_with_flow

OUTDIR = Path(__file__).resolve().parent / "out"
OUTDIR.mkdir(parents=True, exist_ok=True)

def demo_no_flow_csv():
    # Parameters (toy defaults)
    alv = Alveolus(PA_mmHg=100.0, DL_ml_min_mmHg=1.2)
    cap = Capillary(Vb_ml=8e-5, alpha_b_ml_ml_mmHg=3e-5)  # Q=0 => no-flow
    tau = time_constant_s(cap.alpha_b_ml_ml_mmHg, cap.Vb_ml, alv)

    total_t = 2.0 * tau
    steps = 200
    dt = total_t / steps

    Pb = 40.0
    rows = [("t_s", "Pb_numeric", "Pb_analytic")]
    for i in range(steps + 1):
        t = i * dt
        rows.append((t, Pb, pb_analytic(t, alv.PA_mmHg, 40.0, tau)))
        if i < steps:
            Pb = step_numeric(Pb, dt, alv, cap.alpha_b_ml_ml_mmHg, cap.Vb_ml)

    out = OUTDIR / "no_flow_pb.csv"
    with out.open("w", newline="") as f:
        csv.writer(f).writerows(rows)
    return out

def demo_with_flow_csv():
    alv = Alveolus(PA_mmHg=100.0, DL_ml_min_mmHg=1.0)
    cap = Capillary(Vb_ml=1e-4, alpha_b_ml_ml_mmHg=3e-5, Q_ml_s=1e-3)  # 0.1 s transit
    prof = capillary_with_flow_profile(40.0, alv, cap, segments=50)
    out = OUTDIR / "with_flow_profile.csv"
    with out.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(("segment_index", "Pb_mmHg"))
        for i, Pb in enumerate(prof):
            w.writerow((i, Pb))
    # also print exact outlet for sanity
    print("Exact outlet Pb (closed form):", pb_out_with_flow(40.0, alv, cap))
    return out

if __name__ == "__main__":
    print("Wrote:", demo_no_flow_csv())
    print("Wrote:", demo_with_flow_csv())
