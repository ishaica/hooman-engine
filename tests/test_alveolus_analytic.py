import math
from hooman.entities import Alveolus, Capillary
from hooman.systems import time_constant_s, pb_analytic, step_numeric

def test_no_gradient_constant():
    alv = Alveolus(PA_mmHg=100.0, DL_ml_min_mmHg=1.0)
    cap = Capillary(Vb_ml=1e-4, alpha_b_ml_ml_mmHg=3e-5)  # Q=0
    tau = time_constant_s(cap.alpha_b_ml_ml_mmHg, cap.Vb_ml, alv)

    Pb0 = 100.0  # equals PA
    for t in [0.0, 0.5*tau, tau, 2*tau]:
        assert pb_analytic(t, alv.PA_mmHg, Pb0, tau) == 100.0

    dt = tau / 10.0
    Pb = Pb0
    for _ in range(10):
        Pb = step_numeric(Pb, dt, alv, cap.alpha_b_ml_ml_mmHg, cap.Vb_ml)
        assert abs(Pb - 100.0) < 1e-12

def test_analytic_match_small_dt():
    alv = Alveolus(PA_mmHg=100.0, DL_ml_min_mmHg=1.2)
    cap = Capillary(Vb_ml=8e-5, alpha_b_ml_ml_mmHg=3e-5)
    tau = time_constant_s(cap.alpha_b_ml_ml_mmHg, cap.Vb_ml, alv)

    Pb0 = 40.0
    total_t = 2.0 * tau
    steps = 2000
    dt = total_t / steps

    Pb_num = Pb0
    for _ in range(steps):
        Pb_num = step_numeric(Pb_num, dt, alv, cap.alpha_b_ml_ml_mmHg, cap.Vb_ml)

    Pb_exact = pb_analytic(total_t, alv.PA_mmHg, Pb0, tau)
    assert abs(Pb_num - Pb_exact) < 1e-2  # Euler convergence tolerance

def test_time_constant_property():
    alv = Alveolus(PA_mmHg=90.0, DL_ml_min_mmHg=0.8)
    cap = Capillary(Vb_ml=1e-4, alpha_b_ml_ml_mmHg=3e-5)
    tau = time_constant_s(cap.alpha_b_ml_ml_mmHg, cap.Vb_ml, alv)
    Pb0 = 40.0
    Pb_tau = pb_analytic(tau, alv.PA_mmHg, Pb0, tau)
    assert math.isclose(alv.PA_mmHg - Pb_tau, (alv.PA_mmHg - Pb0) / math.e, rel_tol=1e-6)
