/* eslint-disable */
// Auto-exported from items_workspaces/CH-1914.json -> implementation.js_code
// Calculator CH-1914 | slug e7-wafer_fab_equipment-06-004--ch-1914 | https://www.supercalculator.top/calc/e7-wafer_fab_equipment-06-004--ch-1914
// Standard ref: EXT7-SEMIC1
// Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

function calculate(inputs, units) {
  const u = units || {};
  const inp = inputs || {};
  const num = (v, d) => {
    if (v === null || v === undefined || v === '') return d;
    const f = Number(v);
    return Number.isFinite(f) ? f : d;
  };
  const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v));

  const steps = [];
  let n = 0;
  const push = (key, formula, substituted, value, unit) => {
    n += 1;
    steps.push({ step_no: n, key, formula, substituted, value, unit });
  };

  const concUnit = u.hf_concentration || 'wt%';
  const concRaw = num(inp.hf_concentration, 1.0);
  const concFactor = concUnit === 'mol/L' ? 1.0 : 0.49985;
  const C = clamp(concRaw * concFactor, 1e-6, 20.0);
  push('hf_molarity', 'C = w x 10 x rho / M_HF', concRaw + ' ' + concUnit + ' x ' + concFactor, C, 'mol/L');

  const tUnit = u.temperature || '°C';
  const tRaw = num(inp.temperature, 25.0);
  const T_C = tUnit === 'K' ? tRaw - 273.15 : tRaw;
  const T_K = clamp(T_C + 273.15, 273.15, 373.15);
  push('temperature_k', 'T(K) = T(C) + 273.15', T_C + ' + 273.15', T_K, 'K');

  const eUnit = u.etch_time || 's';
  const eRaw = num(inp.etch_time, 60.0);
  const t_s = clamp(eRaw * (eUnit === 'min' ? 60.0 : 1.0), 0.1, 7200.0);
  push('etch_time_s', 't(s) = t x 60 (min->s)', eRaw + ' ' + eUnit, t_s, 's');

  const dUnit = u.particle_diameter || 'nm';
  const dRaw = num(inp.particle_diameter, 100.0);
  const D_nm = clamp(dRaw * (dUnit === 'µm' ? 1000.0 : 1.0), 1.0, 100000.0);
  push('particle_diameter_nm', 'D(nm) = D x 1000 (um->nm)', dRaw + ' ' + dUnit, D_nm, 'nm');

  const oUnit = u.oxide_thickness || 'nm';
  const oRaw = num(inp.oxide_thickness, 10.0);
  const ox_nm = clamp(oRaw * (oUnit === 'Å' ? 0.1 : 1.0), 0.1, 10000.0);
  push('oxide_thickness_nm', 'd_ox(nm) = d_ox x 0.1 (A->nm)', oRaw + ' ' + oUnit, ox_nm, 'nm');

  const mUnit = u.megasonic_intensity || 'W/cm²';
  const mRaw = num(inp.megasonic_intensity, 0.0);
  const I = clamp(mRaw * (mUnit === 'mW/cm²' ? 0.001 : 1.0), 0.0, 5.0);
  push('megasonic_intensity', 'I = I x 0.001 (mW/cm2->W/cm2)', mRaw + ' ' + mUnit, I, 'W/cm²');

  const Ka = 6.76e-4;
  const H = (-Ka + Math.sqrt(Ka * Ka + 4.0 * Ka * C)) / 2.0;
  const pH = -Math.log10(Math.max(H, 1e-12));
  push('ph_value', 'pH = -log10[H+], [H+] = (-Ka + sqrt(Ka^2 + 4KaC))/2', 'Ka=' + Ka + ', C=' + C.toFixed(4), pH, '');

  const ER_ref = 20.0;
  const C_ref = 0.5;
  const T_ref = 298.15;
  const Ea = 20000.0;
  const R = 8.314;
  const arr = Math.exp(-(Ea / R) * (1.0 / T_K - 1.0 / T_ref));
  const ER = ER_ref * (C / C_ref) * arr;
  push('etch_rate', 'ER = ER_ref x (C/C_ref) x exp(-Ea/R x (1/T - 1/T_ref))', 'ER_ref=20 A/min, C/C_ref=' + (C / C_ref).toFixed(4) + ', Arr=' + arr.toFixed(4), ER, 'Å/min');

  const d_A = ER * (t_s / 60.0);
  push('etch_depth', 'd = ER x t(min)', ER.toFixed(3) + ' x ' + (t_s / 60.0).toFixed(4), d_A, 'Å');

  const d_c = 0.05 * D_nm;
  push('characteristic_depth', 'd_c = 0.05 x D', '0.05 x ' + D_nm, d_c, 'Å');

  const f_meg = 1.0 + 0.20 * Math.min(I, 2.0);
  push('megasonic_factor', 'f_meg = 1 + 0.20 x min(I, 2)', '1 + 0.20 x ' + Math.min(I, 2.0).toFixed(3), f_meg, '');

  const eta = 1.0 - Math.exp(-(d_A * f_meg) / d_c);
  const etaPct = clamp(eta * 100.0, 0.0, 100.0);
  push('particle_removal_efficiency', 'eta = [1 - exp(-d x f_meg / d_c)] x 100%', 'd=' + d_A.toFixed(2) + ' A, d_c=' + d_c.toFixed(2) + ' A, f_meg=' + f_meg.toFixed(3), etaPct, '%');

  const ox_A = ox_nm * 10.0;
  const lossRatio = d_A / ox_A;
  push('oxide_loss_ratio', 'R_loss = d / d_ox', d_A.toFixed(2) + ' / ' + ox_A.toFixed(2), lossRatio * 100.0, '%');

  let status = 'safe';
  let idx = 0;
  if (lossRatio > 0.9) { status = 'critical'; idx = 2; }
  else if (etaPct < 70.0) { status = 'critical'; idx = 2; }
  else if (etaPct < 90.0 || lossRatio > 0.5) { status = 'warning'; idx = 1; }
  else { status = 'safe'; idx = 0; }

  return {
    outputs: {
      hf_molarity: C,
      ph_value: pH,
      etch_rate: ER,
      etch_depth: d_A,
      particle_removal_efficiency: etaPct,
      oxide_loss_ratio: lossRatio * 100.0
    },
    steps: steps,
    status: status,
    triggered_threshold_index: idx
  };
}

module.exports = { calculate };
