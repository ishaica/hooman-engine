"""
Alveolar O2 gas exchange (clean and testable).

No-flow:
    dPb/dt = (DL/60)/(alpha_b * Vb) * (PA - Pb)  →  exponential approach to PA (analytic)

With-flow (plug-flow):
    exact outlet: Pb_out = PA - (PA - Pb_in) * exp( - (DL/60)/(alpha_b * Q) )
    profile: divide the total exponent evenly across N segments → smooth spatial curve
"""
import math
from typing import List
from ..entities.alveolus import Alveolus
from ..entities.capillary import Capillary

def _dl_per_s(alv: Alveolus) -> float:
    """Convert DL from mL/min/mmHg to mL/s/mmHg."""
    return alv.DL_ml_min_mmHg / 60.0

def time_constant_s(alpha_b_ml_ml_mmHg: float, Vb_ml: float, alv: Alveolus) -> float:
    """
    Diffusion time constant tau (s) for constant PA in the no-flow case.
        tau = (alpha_b * Vb) / (DL/60)
    """
    DL_s = _dl_per_s(alv)
    if DL_s <= 0:
        raise ValueError("Alveolar DL must be positive.")
    return (alpha_b_ml_ml_mmHg * Vb_ml) / DL_s

def pb_analytic(t_s: float, PA_mmHg: float, Pb0_mmHg: float, tau_s: float) -> float:
    """Closed-form blood PO2 at time t for constant PA: Pb(t) = PA - (PA - Pb0) * exp(-t/tau)."""
    return PA_mmHg - (PA_mmHg - Pb0_mmHg) * math.exp(-t_s / tau_s)

def step_numeric(Pb_mmHg: float, dt_s: float, alv: Alveolus,
                 alpha_b_ml_ml_mmHg: float, Vb_ml: float) -> float:
    """
    Forward-Euler update for the no-flow ODE over dt.
        dPb/dt = (DL/60)/(alpha_b*Vb) * (PA - Pb)
    """
    k = _dl_per_s(alv) / (alpha_b_ml_ml_mmHg * Vb_ml)
    return Pb_mmHg + dt_s * k * (alv.PA_mmHg - Pb_mmHg)

def pb_out_with_flow(Pb_in_mmHg: float, alv: Alveolus, cap: Capillary) -> float:
    """
    Exact outlet PO2 for plug-flow given constant PA.
        Pb_out = PA - (PA - Pb_in) * exp( -Phi ),
    where Phi = (DL/60)/(alpha_b * Q).
    """
    if cap.Q_ml_s <= 0:
        raise ValueError("Q must be > 0 for outlet calculation.")
    DL_s = _dl_per_s(alv)
    Phi = DL_s / (cap.alpha_b_ml_ml_mmHg * cap.Q_ml_s)
    return alv.PA_mmHg - (alv.PA_mmHg - Pb_in_mmHg) * math.exp(-Phi)

def capillary_with_flow_profile(Pb_in_mmHg: float, alv: Alveolus, cap: Capillary,
                                segments: int = 20) -> List[float]:
    """
    Smooth spatial profile of PO2 along the capillary.

    - With flow (Q>0): split the total exponent Phi = (DL/60)/(alpha*Q) evenly across `segments`.
      Each segment multiplies the remaining gradient by exp(-Phi/segments).
    - No-flow (Q==0): show a temporal 'profile' over one time-constant tau, using the exact per-step
      exponential, purely as a visualization of equilibration progress.

    Returns: list of PO2 values after each segment (length == segments).
    """
    if segments <= 0:
        raise ValueError("segments must be >= 1")
    if cap.Q_ml_s < 0:
        raise ValueError("Flow Q must be >= 0")

    # No-flow: temporal curve over one tau as a stand-in spatial profile
    if cap.Q_ml_s == 0.0:
        tau = time_constant_s(cap.alpha_b_ml_ml_mmHg, cap.Vb_ml, alv)
        dt = tau / segments
        Pb = Pb_in_mmHg
        prof = []
        for _ in range(segments):
            # exact update over dt
            Pb = alv.PA_mmHg - (alv.PA_mmHg - Pb) * math.exp(-dt / tau)
            prof.append(Pb)
        return prof

    # With flow: exact plug-flow spatial progression
    DL_s = _dl_per_s(alv)
    Phi = DL_s / (cap.alpha_b_ml_ml_mmHg * cap.Q_ml_s)  # dimensionless
    factor = math.exp(-Phi / segments)
    Pb = Pb_in_mmHg
    prof = []
    for _ in range(segments):
        Pb = alv.PA_mmHg - (alv.PA_mmHg - Pb) * factor
        prof.append(Pb)
    return prof
