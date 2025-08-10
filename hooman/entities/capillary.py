from dataclasses import dataclass

@dataclass
class Capillary:
    """
    Capillary segment under the alveolar patch.

    Vb_ml: blood volume (mL)
    alpha_b_ml_ml_mmHg: O2 solubility/capacitance in blood (mL O2 / mL blood / mmHg)
                        (for MVP we treat Hb effects via effective DL)
    Q_ml_s: blood flow (mL/s). 0 => no-flow scenario.
    """
    Vb_ml: float
    alpha_b_ml_ml_mmHg: float
    Q_ml_s: float = 0.0
