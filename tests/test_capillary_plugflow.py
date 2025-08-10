from hooman.entities import Alveolus, Capillary
from hooman.systems import capillary_with_flow_profile, pb_out_with_flow, time_constant_s, pb_analytic

def test_plugflow_profile_matches_closed_form_outlet():
    alv = Alveolus(PA_mmHg=100.0, DL_ml_min_mmHg=1.0)
    cap = Capillary(Vb_ml=1e-4, alpha_b_ml_ml_mmHg=3e-5, Q_ml_s=1e-3)
    Pb_in = 40.0
    prof = capillary_with_flow_profile(Pb_in, alv, cap, segments=50)
    Pb_out_profile = prof[-1]
    Pb_out_exact = pb_out_with_flow(Pb_in, alv, cap)
    assert abs(Pb_out_profile - Pb_out_exact) < 1e-8

def test_plugflow_converges_with_segments():
    alv = Alveolus(PA_mmHg=100.0, DL_ml_min_mmHg=1.0)
    cap = Capillary(Vb_ml=1e-4, alpha_b_ml_ml_mmHg=3e-5, Q_ml_s=1e-3)
    p20 = capillary_with_flow_profile(40.0, alv, cap, segments=20)[-1]
    p80 = capillary_with_flow_profile(40.0, alv, cap, segments=80)[-1]
    assert abs(p20 - p80) < 1e-6  # exact method → essentially identical

def test_zero_flow_limit_against_analytic():
    alv = Alveolus(PA_mmHg=100.0, DL_ml_min_mmHg=1.0)
    cap = Capillary(Vb_ml=1e-4, alpha_b_ml_ml_mmHg=3e-5, Q_ml_s=0.0)
    tau = time_constant_s(cap.alpha_b_ml_ml_mmHg, cap.Vb_ml, alv)
    Pb0 = 40.0
    segments = 50
    prof = capillary_with_flow_profile(Pb0, alv, cap, segments=segments)
    Pb_end = prof[-1]
    Pb_exact = pb_analytic(tau, alv.PA_mmHg, Pb0, tau)
    assert abs(Pb_end - Pb_exact) < 1e-6
