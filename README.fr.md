[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | **Français** | [Español](README.es.md)

# 0 % contre 100 % : un même calculateur de lavabilité, quatre essais, un écart maximal

[![Domain](https://img.shields.io/badge/domain-Chemistry-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-CH-05-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> Citez ou téléchargez ce dépôt via les trois DOI enregistrés ci-dessus.

**Même distribution de cendres ; seules la densité de séparation et l'échelle de masse changent, et le rendement passe de zéro au maximum.**

| Champ | Valeur |
| --- | --- |
| Type de contenu | `data_trend_report` (trend) |
| Domaine | Chemistry / 化学 (`CH`) |
| Sous-catégorie | Acid-Base & Buffers / 酸碱与缓冲 (`CH-05`) |
| Calculateurs associés | 2 |
| ID de l’article | `TRD-00685` |
| Licence | MIT © TRANSCEND DATA LLC |

## Points clés

> Le rendement en charbon propre passe de 0 % à 100 % sur quatre essais, alors que les unités sont identiques. Le vrai seuil est la densité de séparation face à la fraction la plus légère à 1,30 g/cm³ ; chaque essai reste une référence de conditions extrêmes.

### Questions traitées dans le rapport complet

- **Pourquoi l'essai SI donne-t-il 0 % ?**
- **Les quatre essais utilisent-ils vraiment des systèmes d'unités différents ?**
- **L'écart entre 99,9953 % et 100 % est-il significatif ?**
- **Ces résultats peuvent-ils servir directement à la conception d'une usine ?**

## Matrice des formules et paramètres

### Entrées

| Calculateur | Clé d’entrée | Type | Valeur par défaut | Unité | Unités autorisées |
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

### Sorties

| Calculateur | Clé de sortie | Unité | Précision | Sortie principale |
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

### Formules principales (extraites des étapes src/)

| Calculateur | Formule |
| --- | --- |
| `e12-mineral_processing-03-008--ch-2565` | — |
| `e7-wafer_fab_equipment-06-004--ch-1914` | `C = w x 10 x rho / M_HF` |
| `e7-wafer_fab_equipment-06-004--ch-1914` | `T(K) = T(C) + 273.15` |
| `e7-wafer_fab_equipment-06-004--ch-1914` | `t(s) = t x 60 (min->s)` |
| `e7-wafer_fab_equipment-06-004--ch-1914` | `D(nm) = D x 1000 (um->nm)` |

## Calculateurs associés

Chaque calculateur ci-dessous est une implémentation réelle sans dépendance externe dans `src/`.

- **[Essai densimétrique et lavabilité · Échantillon de 50 kg · Calculateur de rendement théorique en charbon propre](https://www.supercalculator.top/fr/calc/e12-mineral_processing-03-008--ch-2565)** — `CH-2565` / `e12-mineral_processing-03-008--ch-2565`
  - Entrées: mass_130 (kg), mass_140 (kg), mass_150 (kg), mass_160 (kg), mass_170 (kg), mass_180 (kg), ash_130 (%), ash_140 (%), ash_150 (%), ash_160 (%), ash_170 (%), ash_180 (%), separation_density (g/cm3)
  - Sorties: clean_coal_yield (%), clean_coal_ash (%), total_mass (kg), near_density_yield (%), float_yield_130 (%)
  - Référence normative: `EXT12-GBT478` · Source: `src/e12-mineral_processing-03-008--ch-2565.js`, `src/e12-mineral_processing-03-008--ch-2565.py`
- **[Nettoyage humide HF dilué (DHF) — Calculateur d'efficacité d'élimination des particules](https://www.supercalculator.top/fr/calc/e7-wafer_fab_equipment-06-004--ch-1914)** — `CH-1914` / `e7-wafer_fab_equipment-06-004--ch-1914`
  - Entrées: hf_concentration (wt%), temperature (°C), etch_time (s), particle_diameter (nm), oxide_thickness (nm), megasonic_intensity (W/cm²)
  - Sorties: particle_removal_efficiency (%), ph_value (-), hf_molarity (mol/L), etch_rate (Å/min), etch_depth (Å), oxide_loss_ratio (%)
  - Référence normative: `EXT7-SEMIC1` · Source: `src/e7-wafer_fab_equipment-06-004--ch-1914.js`, `src/e7-wafer_fab_equipment-06-004--ch-1914.py`

## Structure du dépôt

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

## Rapport complet

- Rapport complet (rapport de comparaison de données): [https://www.supercalculator.top/fr/insights/coal-washability-unit-system-0-vs-100-clean-coal-yield](https://www.supercalculator.top/fr/insights/coal-washability-unit-system-0-vs-100-clean-coal-yield)

## Démarrage rapide

```bash
# Exécuter tous les calculateurs avec leurs sample_cases
node src/run_all.js

# Un calculateur (Node, CommonJS)
node -e 'const {calculate}=require("./src/e12-mineral_processing-03-008--ch-2565.js"); console.log(calculate({"mass_130":18,"mass_140":12,"mass_150":3,"mass_160":2,"mass_170":6,"mass_180":9,"ash_130":5,"ash_140":8,"ash_150":12,"ash_160":18,"ash_170":25,"ash_180":40,"separation_density":1.5}, {"mass_130":"kg","mass_140":"kg","mass_150":"kg","mass_160":"kg","mass_170":"kg","mass_180":"kg","ash_130":"%","ash_140":"%","ash_150":"%","ash_160":"%","ash_170":"%","ash_180":"%","separation_density":"g/cm3"}));'

# Un calculateur (Python)
python -c "import runpy; m=runpy.run_path('src/e12-mineral_processing-03-008--ch-2565.py'); print(m['calculate']({'mass_130': 18, 'mass_140': 12, 'mass_150': 3, 'mass_160': 2, 'mass_170': 6, 'mass_180': 9, 'ash_130': 5, 'ash_140': 8, 'ash_150': 12, 'ash_160': 18, 'ash_170': 25, 'ash_180': 40, 'separation_density': 1.5}, {'mass_130': 'kg', 'mass_140': 'kg', 'mass_150': 'kg', 'mass_160': 'kg', 'mass_170': 'kg', 'mass_180': 'kg', 'ash_130': '%', 'ash_140': '%', 'ash_150': '%', 'ash_160': '%', 'ash_170': '%', 'ash_180': '%', 'separation_density': 'g/cm3'}))"
```

## Citation et DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## Licence

MIT © TRANSCEND DATA LLC. Voir LICENSE.
