from dataclasses import dataclass

@dataclass
class Alveolus:
    """
    Parameters of one alveolar 'patch'.

    PA_mmHg: alveolar partial pressure of O2 (mmHg)
    DL_ml_min_mmHg: diffusing capacity for O2 (mL O2 / min / mmHg) for this patch
                    (folds area, thickness, and Hb buffering into an effective DL for MVP)
    """
    PA_mmHg: float
    DL_ml_min_mmHg: float
