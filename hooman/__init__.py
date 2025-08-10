"""Hooman — a tiny human-body engine (MVP: alveolar O2 exchange)."""
__version__ = "0.1.0"

from .entities import Alveolus, Capillary
from .systems.gas_exchange import (
    time_constant_s,
    pb_analytic,
    step_numeric,
    capillary_with_flow_profile,
    pb_out_with_flow,
)

__all__ = [
    "Alveolus",
    "Capillary",
    "time_constant_s",
    "pb_analytic",
    "step_numeric",
    "capillary_with_flow_profile",
    "pb_out_with_flow",
]
