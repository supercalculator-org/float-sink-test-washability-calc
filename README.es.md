[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | **Español**

# 0 % frente a 100 %: una misma calculadora de lavabilidad, cuatro ensayos y un contraste total

[![Domain](https://img.shields.io/badge/domain-Chemistry-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-CH-05-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Cite o descargue este repositorio mediante los tres DOI registrados arriba.

**Misma distribución de cenizas; solo cambian la densidad de separación y la escala de masa, y el rendimiento pasa de cero al máximo.**

| Campo | Valor |
| --- | --- |
| Tipo de contenido | `data_trend_report` (trend) |
| Dominio | Chemistry / 化学 (`CH`) |
| Subcategoría | Acid-Base & Buffers / 酸碱与缓冲 (`CH-05`) |
| Calculadoras relacionadas | 2 |
| ID del artículo | `TRD-00685` |
| Licencia | MIT © TRANSCEND DATA LLC |

## Conclusiones clave

> El rendimiento de carbón limpio salta de 0 % a 100 % en cuatro ensayos, pero las unidades son idénticas. El umbral real es la densidad de separación frente a la fracción más ligera de 1,30 g/cm³; cada ensayo es una referencia de condiciones extremas.

### Preguntas respondidas en el informe completo

- **¿Por qué el ensayo SI da 0 %?**
- **¿Los cuatro ensayos usan realmente sistemas de unidades distintos?**
- **¿Es significativa la diferencia entre 99,9953 % y 100 %?**
- **¿Se pueden usar estos resultados directamente para diseñar una planta?**

## Matriz de fórmulas y parámetros

### Entradas

| Calculadora | Clave de entrada | Tipo | Valor por defecto | Unidad | Unidades permitidas |
| --- | --- | --- | ---: | --- | --- |
| `e12-mineral_processing-03-008--ch-2565` | `mass_130` | number | 18 | kg | kg, t, g, lb |
| `e12-mineral_processing-03-008--ch-2565` | `mass_140` | number | 12 | kg | kg, t, g, lb |
| `e12-mineral_processing-03-008--ch-2565` | `mass_150` | number | 3 | kg | kg, t, g, lb |
| `e12-mineral_processing-03-008--ch-2565` | `mass_160` | number | 2 | kg | kg, t, g, lb |
| `e12-mineral_processing-03-008--ch-2565` | `mass_170` | number | 6 | kg | kg, t, g, lb |
| `e12-mineral_processing-03-008--ch-2565` | `mass_180` | number | 9 | kg | kg, t, g, lb |
| `e12-mineral_processing-03-008--ch-2565` | `ash_130` | number | 5 | % | % |
| `e12-mineral_processing-03-008--ch-2565` | `ash_140` | number | 8 | % | % |
| `e12-mineral_processing-03-008--ch-2565` | `ash_150` | number | 12 | % | % |
| `e12-mineral_processing-03-008--ch-2565` | `ash_160` | number | 18 | % | % |
| `e12-mineral_processing-03-008--ch-2565` | `ash_170` | number | 25 | % | % |
| `e12-mineral_processing-03-008--ch-2565` | `ash_180` | number | 40 | % | % |
| `e12-mineral_processing-03-008--ch-2565` | `separation_density` | number | 1.5 | g/cm3 | g/cm3, kg/m3, t/m3 |
| `e7-wafer_fab_equipment-06-004--ch-1914` | `hf_concentration` | number | 1 | wt% | wt%, mol/L |
| `e7-wafer_fab_equipment-06-004--ch-1914` | `temperature` | number | 25 | °C | °C, K |
| `e7-wafer_fab_equipment-06-004--ch-1914` | `etch_time` | number | 60 | s | s, min |
| `e7-wafer_fab_equipment-06-004--ch-1914` | `particle_diameter` | number | 100 | nm | nm, µm |
| `e7-wafer_fab_equipment-06-004--ch-1914` | `oxide_thickness` | number | 10 | nm | nm, Å |
| `e7-wafer_fab_equipment-06-004--ch-1914` | `megasonic_intensity` | number | 0 | W/cm² | W/cm², mW/cm² |

### Salidas

| Calculadora | Clave de salida | Unidad | Precisión | Salida principal |
| --- | --- | --- | ---: | :---: |
| `e12-mineral_processing-03-008--ch-2565` | `clean_coal_yield` | % | 2 | ✓ |
| `e12-mineral_processing-03-008--ch-2565` | `clean_coal_ash` | % | 2 |  |
| `e12-mineral_processing-03-008--ch-2565` | `total_mass` | kg | 3 |  |
| `e12-mineral_processing-03-008--ch-2565` | `near_density_yield` | % | 2 |  |
| `e12-mineral_processing-03-008--ch-2565` | `float_yield_130` | % | 2 |  |
| `e7-wafer_fab_equipment-06-004--ch-1914` | `particle_removal_efficiency` | % | 2 | ✓ |
| `e7-wafer_fab_equipment-06-004--ch-1914` | `ph_value` | - | 3 |  |
| `e7-wafer_fab_equipment-06-004--ch-1914` | `hf_molarity` | mol/L | 4 |  |
| `e7-wafer_fab_equipment-06-004--ch-1914` | `etch_rate` | Å/min | 3 |  |
| `e7-wafer_fab_equipment-06-004--ch-1914` | `etch_depth` | Å | 2 |  |
| `e7-wafer_fab_equipment-06-004--ch-1914` | `oxide_loss_ratio` | % | 2 |  |

### Fórmulas principales (extraídas de los pasos en src/)

| Calculadora | Fórmula |
| --- | --- |
| `e12-mineral_processing-03-008--ch-2565` | — |
| `e7-wafer_fab_equipment-06-004--ch-1914` | `C = w x 10 x rho / M_HF` |
| `e7-wafer_fab_equipment-06-004--ch-1914` | `T(K) = T(C) + 273.15` |
| `e7-wafer_fab_equipment-06-004--ch-1914` | `t(s) = t x 60 (min->s)` |
| `e7-wafer_fab_equipment-06-004--ch-1914` | `D(nm) = D x 1000 (um->nm)` |

## Calculadoras relacionadas

Cada calculadora inferior es una implementación real sin dependencias externas en `src/`.

- **[Ensayo de flotación-hundimiento y lavabilidad · Muestra de 50 kg · Calculadora de rendimiento teórico de carbón limpio](https://www.supercalculator.top/es/calc/e12-mineral_processing-03-008--ch-2565)** — `CH-2565` / `e12-mineral_processing-03-008--ch-2565`
  - Entradas: mass_130 (kg), mass_140 (kg), mass_150 (kg), mass_160 (kg), mass_170 (kg), mass_180 (kg), ash_130 (%), ash_140 (%), ash_150 (%), ash_160 (%), ash_170 (%), ash_180 (%), separation_density (g/cm3)
  - Salidas: clean_coal_yield (%), clean_coal_ash (%), total_mass (kg), near_density_yield (%), float_yield_130 (%)
  - Referencia normativa: `EXT12-GBT478` · Código fuente: `src/e12-mineral_processing-03-008--ch-2565.js`, `src/e12-mineral_processing-03-008--ch-2565.py`
- **[Limpieza húmeda con HF diluido (DHF) — Calculadora de eficiencia de eliminación de partículas](https://www.supercalculator.top/es/calc/e7-wafer_fab_equipment-06-004--ch-1914)** — `CH-1914` / `e7-wafer_fab_equipment-06-004--ch-1914`
  - Entradas: hf_concentration (wt%), temperature (°C), etch_time (s), particle_diameter (nm), oxide_thickness (nm), megasonic_intensity (W/cm²)
  - Salidas: particle_removal_efficiency (%), ph_value (-), hf_molarity (mol/L), etch_rate (Å/min), etch_depth (Å), oxide_loss_ratio (%)
  - Referencia normativa: `EXT7-SEMIC1` · Código fuente: `src/e7-wafer_fab_equipment-06-004--ch-1914.js`, `src/e7-wafer_fab_equipment-06-004--ch-1914.py`

## Estructura del repositorio

```text
0-vs-100-one-washability-calculator-four-runs-a-full-scale-spread/
├── README.md · README.zh-CN.md · README.zh-TW.md
├── README.ja.md · README.fr.md · README.es.md
├── insights.md
├── SKILL.md
├── mcp-config.json
├── preview.html
├── package.json
├── LICENSE
├── src/   (one .js + .py per calculator, plus run_all.js)
├── data/  (sample_cases.json, chart_data.json)
└── assets/ (optional cover.webp)
```

## Informe completo

- Informe completo (informe de comparación de datos): [https://www.supercalculator.top/es/insights/coal-washability-unit-system-0-vs-100-clean-coal-yield](https://www.supercalculator.top/es/insights/coal-washability-unit-system-0-vs-100-clean-coal-yield)

## Ejecución rápida

```bash
# Ejecutar todas las calculadoras con sus sample_cases
node src/run_all.js

# Una calculadora (Node, CommonJS)
node -e 'const {calculate}=require("./src/e12-mineral_processing-03-008--ch-2565.js"); console.log(calculate({"mass_130":18,"mass_140":12,"mass_150":3,"mass_160":2,"mass_170":6,"mass_180":9,"ash_130":5,"ash_140":8,"ash_150":12,"ash_160":18,"ash_170":25,"ash_180":40,"separation_density":1.5}, {"mass_130":"kg","mass_140":"kg","mass_150":"kg","mass_160":"kg","mass_170":"kg","mass_180":"kg","ash_130":"%","ash_140":"%","ash_150":"%","ash_160":"%","ash_170":"%","ash_180":"%","separation_density":"g/cm3"}));'

# Una calculadora (Python)
python -c "import runpy; m=runpy.run_path('src/e12-mineral_processing-03-008--ch-2565.py'); print(m['calculate']({'mass_130': 18, 'mass_140': 12, 'mass_150': 3, 'mass_160': 2, 'mass_170': 6, 'mass_180': 9, 'ash_130': 5, 'ash_140': 8, 'ash_150': 12, 'ash_160': 18, 'ash_170': 25, 'ash_180': 40, 'separation_density': 1.5}, {'mass_130': 'kg', 'mass_140': 'kg', 'mass_150': 'kg', 'mass_160': 'kg', 'mass_170': 'kg', 'mass_180': 'kg', 'ash_130': '%', 'ash_140': '%', 'ash_150': '%', 'ash_160': '%', 'ash_170': '%', 'ash_180': '%', 'separation_density': 'g/cm3'}))"
```

## Cita y DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Licencia

MIT © TRANSCEND DATA LLC. Véase LICENSE.
