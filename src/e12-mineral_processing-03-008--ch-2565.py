# Auto-exported from items_workspaces/CH-2565.json -> implementation.python_code
# Calculator CH-2565 | slug e12-mineral_processing-03-008--ch-2565 | https://www.supercalculator.top/calc/e12-mineral_processing-03-008--ch-2565
# Standard ref: EXT12-GBT478
# Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

import math

def calculate(inputs: dict, units: dict) -> dict:
    inp = inputs or {}
    u = units or {}

    def num(k, d):
        v = inp.get(k, d)
        if v is None or v == '':
            return d
        try:
            n = float(v)
        except (TypeError, ValueError):
            return d
        return n if math.isfinite(n) else d

    def mass_factor(unit):
        if unit == 't':
            return 1000.0
        if unit == 'g':
            return 0.001
        if unit == 'lb':
            return 0.45359237
        return 1.0

    def dens_factor(unit):
        if unit == 'kg/m3':
            return 0.001
        if unit == 't/m3':
            return 1.0
        return 1.0

    keys = ['130', '140', '150', '160', '170', '180']
    dens = [1.30, 1.40, 1.50, 1.60, 1.70, 1.80]
    def_m = [18, 12, 3, 2, 6, 9]
    def_a = [5, 8, 12, 18, 25, 40]

    masses = []
    for i, k in enumerate(keys):
        unit = u.get('mass_' + k, 'kg')
        masses.append(max(0.0, num('mass_' + k, def_m[i]) * mass_factor(unit)))

    ashes = []
    for i, k in enumerate(keys):
        ashes.append(min(100.0, max(0.0, num('ash_' + k, def_a[i]))))

    sep = max(1.0, min(2.2, num('separation_density', 1.50) * dens_factor(u.get('separation_density', 'g/cm3'))))

    steps = []
    M = sum(masses)
    steps.append({'step_no': 1, 'key': 'total_mass', 'formula': 'M = Σ m_i', 'substituted': 'M = ' + ' + '.join('%.3f' % v for v in masses), 'value': M, 'unit': 'kg'})

    if not (M > 0):
        return {
            'outputs': {'clean_coal_yield': 0.0, 'clean_coal_ash': 0.0, 'total_mass': 0.0, 'near_density_yield': 0.0, 'float_yield_130': 0.0},
            'steps': steps,
            'status': 'critical',
            'triggered_threshold_index': 2
        }

    yields = [m / M * 100.0 for m in masses]
    steps.append({'step_no': 2, 'key': 'yield_i', 'formula': 'γ_i = m_i / M × 100%', 'substituted': 'γ = [' + ', '.join('%.2f' % v for v in yields) + ']', 'value': yields[0], 'unit': '%'})

    clean_yield = 0.0
    clean_ash_num = 0.0
    for i in range(6):
        if dens[i] <= sep + 1e-9:
            clean_yield += yields[i]
            clean_ash_num += yields[i] * ashes[i]

    clean_ash = clean_ash_num / clean_yield if clean_yield > 0 else 0.0
    steps.append({'step_no': 3, 'key': 'clean_coal_yield', 'formula': 'γ_c = Σ_{ρ_i ≤ ρ_c} γ_i', 'substituted': 'γ_c = %.2f%%' % clean_yield, 'value': clean_yield, 'unit': '%'})
    steps.append({'step_no': 4, 'key': 'clean_coal_ash', 'formula': 'A_c = Σ(γ_i·A_i)/Σγ_i', 'substituted': 'A_c = %.2f%%' % clean_ash, 'value': clean_ash, 'unit': '%'})

    k = 0
    for i in range(6):
        if dens[i] <= sep + 1e-9:
            k = i

    near = yields[k] + (yields[k + 1] if k + 1 < 6 else 0.0)
    steps.append({'step_no': 5, 'key': 'near_density_yield', 'formula': 'γ_±0.1 = γ_k + γ_{k+1}', 'substituted': 'γ_±0.1 = %.2f%%' % near, 'value': near, 'unit': '%'})

    status = 'safe'
    idx = 0
    if near > 20:
        status = 'critical'
        idx = 2
    elif near > 10:
        status = 'warning'
        idx = 1

    steps.append({'step_no': 6, 'key': 'washability_class', 'formula': 'near ≤ 10 → 易选; 10 < near ≤ 20 → 中等可选; near > 20 → 难选', 'substituted': 'near = %.2f%%' % near, 'value': near, 'unit': '%'})

    return {
        'outputs': {
            'clean_coal_yield': round(clean_yield, 4),
            'clean_coal_ash': round(clean_ash, 4),
            'total_mass': round(M, 4),
            'near_density_yield': round(near, 4),
            'float_yield_130': round(yields[0], 4)
        },
        'steps': steps,
        'status': status,
        'triggered_threshold_index': idx
    }


if __name__ == '__main__':
    import json
    print(json.dumps(calculate({'mass_130': 18, 'mass_140': 12, 'mass_150': 3, 'mass_160': 2, 'mass_170': 6, 'mass_180': 9, 'ash_130': 5, 'ash_140': 8, 'ash_150': 12, 'ash_160': 18, 'ash_170': 25, 'ash_180': 40, 'separation_density': 1.5}, {'mass_130': 'kg', 'mass_140': 'kg', 'mass_150': 'kg', 'mass_160': 'kg', 'mass_170': 'kg', 'mass_180': 'kg', 'ash_130': '%', 'ash_140': '%', 'ash_150': '%', 'ash_160': '%', 'ash_170': '%', 'ash_180': '%', 'separation_density': 'g/cm3'}), ensure_ascii=False, indent=2))
