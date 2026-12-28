/* eslint-disable */
// Auto-exported from items_workspaces/CH-2565.json -> implementation.js_code
// Calculator CH-2565 | slug e12-mineral_processing-03-008--ch-2565 | https://www.supercalculator.top/calc/e12-mineral_processing-03-008--ch-2565
// Standard ref: EXT12-GBT478
// Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

function calculate(inputs, units) {
  const inp = inputs || {};
  const u = units || {};
  const num = (k, d) => {
    const v = inp[k];
    if (v === undefined || v === null || v === '') return d;
    const n = Number(v);
    return Number.isFinite(n) ? n : d;
  };
  const massFactor = (unit) => {
    if (unit === 't') return 1000;
    if (unit === 'g') return 0.001;
    if (unit === 'lb') return 0.45359237;
    return 1;
  };
  const densFactor = (unit) => {
    if (unit === 'kg/m3') return 0.001;
    if (unit === 't/m3') return 1;
    return 1;
  };
  const keys = ['130', '140', '150', '160', '170', '180'];
  const dens = [1.30, 1.40, 1.50, 1.60, 1.70, 1.80];
  const defM = [18, 12, 3, 2, 6, 9];
  const defA = [5, 8, 12, 18, 25, 40];
  const masses = keys.map((k, i) => {
    const unit = u['mass_' + k] || 'kg';
    return Math.max(0, num('mass_' + k, defM[i]) * massFactor(unit));
  });
  const ashes = keys.map((k, i) => Math.min(100, Math.max(0, num('ash_' + k, defA[i]))));
  const sep = Math.max(1.0, Math.min(2.2, num('separation_density', 1.50) * densFactor(u['separation_density'] || 'g/cm3')));
  const steps = [];
  const M = masses.reduce((a, b) => a + b, 0);
  steps.push({ step_no: 1, key: 'total_mass', formula: 'M = Σ m_i', substituted: 'M = ' + masses.map(v => v.toFixed(3)).join(' + '), value: M, unit: 'kg' });
  if (!(M > 0)) {
    return {
      outputs: { clean_coal_yield: 0, clean_coal_ash: 0, total_mass: 0, near_density_yield: 0, float_yield_130: 0 },
      steps: steps,
      status: 'critical',
      triggered_threshold_index: 2
    };
  }
  const yields = masses.map(m => m / M * 100);
  steps.push({ step_no: 2, key: 'yield_i', formula: 'γ_i = m_i / M × 100%', substituted: 'γ = [' + yields.map(v => v.toFixed(2)).join(', ') + ']', value: yields[0], unit: '%' });
  let cleanYield = 0;
  let cleanAshNum = 0;
  for (let i = 0; i < 6; i++) {
    if (dens[i] <= sep + 1e-9) {
      cleanYield += yields[i];
      cleanAshNum += yields[i] * ashes[i];
    }
  }
  const cleanAsh = cleanYield > 0 ? cleanAshNum / cleanYield : 0;
  steps.push({ step_no: 3, key: 'clean_coal_yield', formula: 'γ_c = Σ_{ρ_i ≤ ρ_c} γ_i', substituted: 'γ_c = ' + cleanYield.toFixed(2) + '%', value: cleanYield, unit: '%' });
  steps.push({ step_no: 4, key: 'clean_coal_ash', formula: 'A_c = Σ(γ_i·A_i)/Σγ_i', substituted: 'A_c = ' + cleanAsh.toFixed(2) + '%', value: cleanAsh, unit: '%' });
  let k = 0;
  for (let i = 0; i < 6; i++) {
    if (dens[i] <= sep + 1e-9) k = i;
  }
  const near = yields[k] + (k + 1 < 6 ? yields[k + 1] : 0);
  steps.push({ step_no: 5, key: 'near_density_yield', formula: 'γ_±0.1 = γ_k + γ_{k+1}', substituted: 'γ_±0.1 = ' + near.toFixed(2) + '%', value: near, unit: '%' });
  let status = 'safe';
  let idx = 0;
  if (near > 20) { status = 'critical'; idx = 2; }
  else if (near > 10) { status = 'warning'; idx = 1; }
  steps.push({ step_no: 6, key: 'washability_class', formula: 'near ≤ 10 → 易选; 10 < near ≤ 20 → 中等可选; near > 20 → 难选', substituted: 'near = ' + near.toFixed(2) + '%', value: near, unit: '%' });
  return {
    outputs: {
      clean_coal_yield: Number(cleanYield.toFixed(4)),
      clean_coal_ash: Number(cleanAsh.toFixed(4)),
      total_mass: Number(M.toFixed(4)),
      near_density_yield: Number(near.toFixed(4)),
      float_yield_130: Number(yields[0].toFixed(4))
    },
    steps: steps,
    status: status,
    triggered_threshold_index: idx
  };
}

module.exports = { calculate };
