---
name: 0-vs-100-one-washability-calculator-four-runs-a-full-scale-spread
description: 'Data comparison report: 0% vs 100%: One Washability Calculator, Four Runs, a Full-Scale Spread. 2 dependency-free calculators with step-by-step formulas, units, thresholds and sample cases. Run python/node scripts under src/ locally; no network access required.'
triggers:
  - '0% vs 100%: One Washability Calculator, Four Runs, a Full-Scale Spread'
  - 'float-sink test'
  - 'washability curve'
  - 'clean coal yield'
  - 'separation density'
  - 'unit system'
  - 'e12-mineral_processing-03-008--ch-2565'
  - 'e7-wafer_fab_equipment-06-004--ch-1914'
---

# 0% vs 100%: One Washability Calculator, Four Runs, a Full-Scale Spread

[![Domain](https://img.shields.io/badge/domain-Chemistry-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-CH-05-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

Same ash distribution, only separation density and mass scale changed — clean coal yield jumps from zero to full.

Domain: **Chemistry / 化学** (`CH`), sub-category `CH-05` (Acid-Base & Buffers). Article `TRD-00685`, key `coal-washability-unit-system-0-vs-100-clean-coal-yield`.

## What this skill provides

- 2 real calculators, each implemented as a pure function in `src/<slug>.js` (CommonJS `calculate(inputs, units)`) and `src/<slug>.py` (Python `calculate(inputs, units)`).
- Every call returns `{ outputs, steps, status, triggered_threshold_index }`; `steps` is a numbered, fully substituted formula chain suitable for audit trails.
- `data/sample_cases.json` holds 5 typical operating cases per calculator; `data/chart_data.json` (trend reports) holds the raw comparison series.
- Zero network calls, zero external dependencies, zero data retention.

## Tools, inputs and outputs

### `CH-2565` — Float-Sink Test & Washability · 50 kg Coal Sample · Theoretical Clean Coal Yield Calculator

- Slug: `e12-mineral_processing-03-008--ch-2565` · Site: https://www.supercalculator.top/calc/e12-mineral_processing-03-008--ch-2565 · Standard: `EXT12-GBT478`
- Source: `src/e12-mineral_processing-03-008--ch-2565.js` / `src/e12-mineral_processing-03-008--ch-2565.py`
- Inputs:
  - `mass_130` (number, default `18`, unit `kg`, allowed: kg / t / g / lb)
  - `mass_140` (number, default `12`, unit `kg`, allowed: kg / t / g / lb)
  - `mass_150` (number, default `3`, unit `kg`, allowed: kg / t / g / lb)
  - `mass_160` (number, default `2`, unit `kg`, allowed: kg / t / g / lb)
  - `mass_170` (number, default `6`, unit `kg`, allowed: kg / t / g / lb)
  - `mass_180` (number, default `9`, unit `kg`, allowed: kg / t / g / lb)
  - `ash_130` (number, default `5`, unit `%`, allowed: %)
  - `ash_140` (number, default `8`, unit `%`, allowed: %)
  - `ash_150` (number, default `12`, unit `%`, allowed: %)
  - `ash_160` (number, default `18`, unit `%`, allowed: %)
  - `ash_170` (number, default `25`, unit `%`, allowed: %)
  - `ash_180` (number, default `40`, unit `%`, allowed: %)
  - `separation_density` (number, default `1.5`, unit `g/cm3`, allowed: g/cm3 / kg/m3 / t/m3)
- Outputs:
  - `clean_coal_yield` (unit `%`, precision 2, PRIMARY)
  - `clean_coal_ash` (unit `%`, precision 2)
  - `total_mass` (unit `kg`, precision 3)
  - `near_density_yield` (unit `%`, precision 2)
  - `float_yield_130` (unit `%`, precision 2)

### `CH-1914` — Dilute HF (DHF) Wet Clean — Particle Removal Efficiency Calculator

- Slug: `e7-wafer_fab_equipment-06-004--ch-1914` · Site: https://www.supercalculator.top/calc/e7-wafer_fab_equipment-06-004--ch-1914 · Standard: `EXT7-SEMIC1`
- Source: `src/e7-wafer_fab_equipment-06-004--ch-1914.js` / `src/e7-wafer_fab_equipment-06-004--ch-1914.py`
- Inputs:
  - `hf_concentration` (number, default `1`, unit `wt%`, allowed: wt% / mol/L)
  - `temperature` (number, default `25`, unit `°C`, allowed: °C / K)
  - `etch_time` (number, default `60`, unit `s`, allowed: s / min)
  - `particle_diameter` (number, default `100`, unit `nm`, allowed: nm / µm)
  - `oxide_thickness` (number, default `10`, unit `nm`, allowed: nm / Å)
  - `megasonic_intensity` (number, default `0`, unit `W/cm²`, allowed: W/cm² / mW/cm²)
- Outputs:
  - `particle_removal_efficiency` (unit `%`, precision 2, PRIMARY)
  - `ph_value` (unit `-`, precision 3)
  - `hf_molarity` (unit `mol/L`, precision 4)
  - `etch_rate` (unit `Å/min`, precision 3)
  - `etch_depth` (unit `Å`, precision 2)
  - `oxide_loss_ratio` (unit `%`, precision 2)
- Formulas:
  - `C = w x 10 x rho / M_HF`
  - `T(K) = T(C) + 273.15`
  - `t(s) = t x 60 (min->s)`
  - `D(nm) = D x 1000 (um->nm)`

## When to use

- Answering quantitative questions in Chemistry / Acid-Base & Buffers, especially unit conversions and threshold interpretation.
- Reproducing any number in the linked Insights article from first principles.
- Building an auditable calculation chain; each `steps` entry carries `formula`, `substituted`, `value` and `unit`.
- Cross-checking against the hosted calculators at https://www.supercalculator.top/calc/<slug> or exporting a PDF report with an audit chain.

## Commands (local scripts)

```bash
# Run every calculator against its sample_cases (no install needed)
node src/run_all.js

# One calculator, Node
node -e 'const {calculate}=require("./src/e12-mineral_processing-03-008--ch-2565.js"); console.log(calculate({"mass_130":18,"mass_140":12,"mass_150":3,"mass_160":2,"mass_170":6,"mass_180":9,"ash_130":5,"ash_140":8,"ash_150":12,"ash_160":18,"ash_170":25,"ash_180":40,"separation_density":1.5}, {"mass_130":"kg","mass_140":"kg","mass_150":"kg","mass_160":"kg","mass_170":"kg","mass_180":"kg","ash_130":"%","ash_140":"%","ash_150":"%","ash_160":"%","ash_170":"%","ash_180":"%","separation_density":"g/cm3"}));'

# One calculator, Python
python -c "import runpy; m=runpy.run_path('src/e12-mineral_processing-03-008--ch-2565.py'); print(m['calculate']({'mass_130': 18, 'mass_140': 12, 'mass_150': 3, 'mass_160': 2, 'mass_170': 6, 'mass_180': 9, 'ash_130': 5, 'ash_140': 8, 'ash_150': 12, 'ash_160': 18, 'ash_170': 25, 'ash_180': 40, 'separation_density': 1.5}, {'mass_130': 'kg', 'mass_140': 'kg', 'mass_150': 'kg', 'mass_160': 'kg', 'mass_170': 'kg', 'mass_180': 'kg', 'ash_130': '%', 'ash_140': '%', 'ash_150': '%', 'ash_160': '%', 'ash_170': '%', 'ash_180': '%', 'separation_density': 'g/cm3'}))"

# Open the offline interactive preview
# double-click preview.html (single file, no CDN)
```

## Citation & DOI

This repository is registered under three primary DOIs:

- Zenodo: [10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952)
- Kaggle: [10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451)
- HuggingFace: [10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Reference

- Full report: https://www.supercalculator.top/insights/coal-washability-unit-system-0-vs-100-clean-coal-yield
- MCP config example: `mcp-config.json` (stateless JSON-RPC, zero-retention)
- License: MIT © TRANSCEND DATA LLC
