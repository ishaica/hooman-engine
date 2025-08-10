# hooman — human-body engine (MVP: Alveolus O₂ exchange)

**What it does (v0.1):** simulates oxygen diffusion from an alveolus into capillary blood.

- **Analytic** and **numeric** solution for no-flow (single blood compartment).
- **Exact plug-flow** outlet with a smooth **profile along the capillary** (with-flow).
- Clean tests with closed-form checks.

## Quick start

```bash
# from the project root
pip install -e .

# run a tiny demo that writes CSVs
python -m hooman.examples.alveolus_demo

# run tests
pip install pytest
pytest -q
