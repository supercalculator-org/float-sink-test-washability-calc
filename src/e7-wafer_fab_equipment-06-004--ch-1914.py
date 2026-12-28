# Auto-exported from items_workspaces/CH-1914.json -> implementation.python_code
# Calculator CH-1914 | slug e7-wafer_fab_equipment-06-004--ch-1914 | https://www.supercalculator.top/calc/e7-wafer_fab_equipment-06-004--ch-1914
# Standard ref: EXT7-SEMIC1
# Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

import math


def calculate(inputs: dict, units: dict) -> dict:
    u = units or {}
    inp = inputs or {}

    def num(v, d):
        if v is None or v == "":
            return d
        try:
            f = float(v)
        except (TypeError, ValueError):
            return d
        return f if math.isfinite(f) else d

    def clamp(v, lo, hi):
        return min(hi, max(lo, v))

    steps = []
    counter = {"n": 0}

    def push(key, formula, substituted, value, unit):
        counter["n"] += 1
        steps.append({
            "step_no": counter["n"],
            "key": key,
            "formula": formula,
            "substituted": substituted,
            "value": value,
            "unit": unit,
        })

    conc_unit = u.get("hf_concentration", "wt%")
    conc_raw = num(inp.get("hf_concentration"), 1.0)
    conc_factor = 1.0 if conc_unit == "mol/L" else 0.49985
    C = clamp(conc_raw * conc_factor, 1e-6, 20.0)
    push("hf_molarity", "C = w x 10 x rho / M_HF", f"{conc_raw} {conc_unit} x {conc_factor}", C, "mol/L")

    t_unit = u.get("temperature", "°C")
    t_raw = num(inp.get("temperature"), 25.0)
    T_C = t_raw - 273.15 if t_unit == "K" else t_raw
    T_K = clamp(T_C + 273.15, 273.15, 373.15)
    push("temperature_k", "T(K) = T(C) + 273.15", f"{T_C} + 273.15", T_K, "K")

    e_unit = u.get("etch_time", "s")
    e_raw = num(inp.get("etch_time"), 60.0)
    t_s = clamp(e_raw * (60.0 if e_unit == "min" else 1.0), 0.1, 7200.0)
    push("etch_time_s", "t(s) = t x 60 (min->s)", f"{e_raw} {e_unit}", t_s, "s")

    d_unit = u.get("particle_diameter", "nm")
    d_raw = num(inp.get("particle_diameter"), 100.0)
    D_nm = clamp(d_raw * (1000.0 if d_unit == "µm" else 1.0), 1.0, 100000.0)
    push("particle_diameter_nm", "D(nm) = D x 1000 (um->nm)", f"{d_raw} {d_unit}", D_nm, "nm")

    o_unit = u.get("oxide_thickness", "nm")
    o_raw = num(inp.get("oxide_thickness"), 10.0)
    ox_nm = clamp(o_raw * (0.1 if o_unit == "Å" else 1.0), 0.1, 10000.0)
    push("oxide_thickness_nm", "d_ox(nm) = d_ox x 0.1 (A->nm)", f"{o_raw} {o_unit}", ox_nm, "nm")

    m_unit = u.get("megasonic_intensity", "W/cm²")
    m_raw = num(inp.get("megasonic_intensity"), 0.0)
    I = clamp(m_raw * (0.001 if m_unit == "mW/cm²" else 1.0), 0.0, 5.0)
    push("megasonic_intensity", "I = I x 0.001 (mW/cm2->W/cm2)", f"{m_raw} {m_unit}", I, "W/cm²")

    Ka = 6.76e-4
    H = (-Ka + math.sqrt(Ka * Ka + 4.0 * Ka * C)) / 2.0
    pH = -math.log10(max(H, 1e-12))
    push("ph_value", "pH = -log10[H+], [H+] = (-Ka + sqrt(Ka^2 + 4KaC))/2", f"Ka={Ka}, C={C:.4f}", pH, "")

    ER_ref = 20.0
    C_ref = 0.5
    T_ref = 298.15
    Ea = 20000.0
    R = 8.314
    arr = math.exp(-(Ea / R) * (1.0 / T_K - 1.0 / T_ref))
    ER = ER_ref * (C / C_ref) * arr
    push("etch_rate", "ER = ER_ref x (C/C_ref) x exp(-Ea/R x (1/T - 1/T_ref))", f"ER_ref=20 A/min, C/C_ref={C / C_ref:.4f}, Arr={arr:.4f}", ER, "Å/min")

    d_A = ER * (t_s / 60.0)
    push("etch_depth", "d = ER x t(min)", f"{ER:.3f} x {t_s / 60.0:.4f}", d_A, "Å")

    d_c = 0.05 * D_nm
    push("characteristic_depth", "d_c = 0.05 x D", f"0.05 x {D_nm}", d_c, "Å")

    f_meg = 1.0 + 0.20 * min(I, 2.0)
    push("megasonic_factor", "f_meg = 1 + 0.20 x min(I, 2)", f"1 + 0.20 x {min(I, 2.0):.3f}", f_meg, "")

    eta = 1.0 - math.exp(-(d_A * f_meg) / d_c)
    eta_pct = clamp(eta * 100.0, 0.0, 100.0)
    push("particle_removal_efficiency", "eta = [1 - exp(-d x f_meg / d_c)] x 100%", f"d={d_A:.2f} A, d_c={d_c:.2f} A, f_meg={f_meg:.3f}", eta_pct, "%")

    ox_A = ox_nm * 10.0
    loss_ratio = d_A / ox_A
    push("oxide_loss_ratio", "R_loss = d / d_ox", f"{d_A:.2f} / {ox_A:.2f}", loss_ratio * 100.0, "%")

    status = "safe"
    idx = 0
    if loss_ratio > 0.9:
        status = "critical"
        idx = 2
    elif eta_pct < 70.0:
        status = "critical"
        idx = 2
    elif eta_pct < 90.0 or loss_ratio > 0.5:
        status = "warning"
        idx = 1
    else:
        status = "safe"
        idx = 0

    return {
        "outputs": {
            "hf_molarity": C,
            "ph_value": pH,
            "etch_rate": ER,
            "etch_depth": d_A,
            "particle_removal_efficiency": eta_pct,
            "oxide_loss_ratio": loss_ratio * 100.0,
        },
        "steps": steps,
        "status": status,
        "triggered_threshold_index": idx,
    }


if __name__ == '__main__':
    import json
    print(json.dumps(calculate({'hf_concentration': 1, 'temperature': 25, 'etch_time': 60, 'particle_diameter': 100, 'oxide_thickness': 10, 'megasonic_intensity': 0}, {'hf_concentration': 'wt%', 'temperature': '°C', 'etch_time': 's', 'particle_diameter': 'nm', 'oxide_thickness': 'nm', 'megasonic_intensity': 'W/cm²'}), ensure_ascii=False, indent=2))
