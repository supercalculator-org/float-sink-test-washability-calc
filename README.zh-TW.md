[English](README.md) | [简体中文](README.zh-CN.md) | **繁體中文** | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# 0% 對 100%：同一臺浮沉試驗計算器，四組引數跑出滿量程反差

[![Domain](https://img.shields.io/badge/domain-Chemistry-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-CH-05-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 可透過上方三個已註冊 DOI 引用或下載本儲存庫。

**同一套灰分分佈，只改分選密度與質量量級，理論精煤產率就從歸零跳到滿值。**

| 項目 | 值 |
| --- | --- |
| 內容類型 | `data_trend_report` (trend) |
| 所屬領域 | Chemistry / 化学 (`CH`) |
| 二級子類 | Acid-Base & Buffers / 酸碱与缓冲 (`CH-05`) |
| 關聯算子 | 2 |
| 文章 ID | `TRD-00685` |
| 授權條款 | MIT © TRANSCEND DATA LLC |

## 核心結論

> 四組引數的理論精煤產率從 0% 到 100%，但四組單位欄位完全一致；真正的分水嶺是分選密度是否低於最輕密度級 1.30 g/cm³。所有組均為極端工況邊界參考。

### 完整報告中的高頻問題

- **為什麼 SI 組是 0%？**
- **四組真的用了不同單位制嗎？**
- **99.9953% 和 100% 的差別有意義嗎？**
- **這些結果能直接用於選煤廠設計嗎？**

## 公式與參數對照表

### 輸入參數

| 算子 | 入參鍵 | 類型 | 預設值 | 單位 | 允許單位 |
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

### 輸出結果

| 算子 | 出參鍵 | 單位 | 精度 | 主輸出 |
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

### 核心公式（摘自 src/ 分步計算）

| 算子 | 公式 |
| --- | --- |
| `e12-mineral_processing-03-008--ch-2565` | — |
| `e7-wafer_fab_equipment-06-004--ch-1914` | `C = w x 10 x rho / M_HF` |
| `e7-wafer_fab_equipment-06-004--ch-1914` | `T(K) = T(C) + 273.15` |
| `e7-wafer_fab_equipment-06-004--ch-1914` | `t(s) = t x 60 (min->s)` |
| `e7-wafer_fab_equipment-06-004--ch-1914` | `D(nm) = D x 1000 (um->nm)` |

## 關聯算子清單

下列算子均在 `src/` 中提供真實、零外部依賴的實作。

- **[浮沉試驗與可選性 · 煤樣 50 kg · 理論精煤產率計算器](https://www.supercalculator.top/zh-tw/calc/e12-mineral_processing-03-008--ch-2565)** — `CH-2565` / `e12-mineral_processing-03-008--ch-2565`
  - 輸入參數: mass_130 (kg), mass_140 (kg), mass_150 (kg), mass_160 (kg), mass_170 (kg), mass_180 (kg), ash_130 (%), ash_140 (%), ash_150 (%), ash_160 (%), ash_170 (%), ash_180 (%), separation_density (g/cm3)
  - 輸出結果: clean_coal_yield (%), clean_coal_ash (%), total_mass (kg), near_density_yield (%), float_yield_130 (%)
  - 標準依據: `EXT12-GBT478` · 原始碼: `src/e12-mineral_processing-03-008--ch-2565.js`, `src/e12-mineral_processing-03-008--ch-2565.py`
- **[DHF稀氫氟酸溼法清洗 · 顆粒去除效率計算器](https://www.supercalculator.top/zh-tw/calc/e7-wafer_fab_equipment-06-004--ch-1914)** — `CH-1914` / `e7-wafer_fab_equipment-06-004--ch-1914`
  - 輸入參數: hf_concentration (wt%), temperature (°C), etch_time (s), particle_diameter (nm), oxide_thickness (nm), megasonic_intensity (W/cm²)
  - 輸出結果: particle_removal_efficiency (%), ph_value (-), hf_molarity (mol/L), etch_rate (Å/min), etch_depth (Å), oxide_loss_ratio (%)
  - 標準依據: `EXT7-SEMIC1` · 原始碼: `src/e7-wafer_fab_equipment-06-004--ch-1914.js`, `src/e7-wafer_fab_equipment-06-004--ch-1914.py`

## 儲存庫結構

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

## 完整報告

- 完整報告 (資料對比報告): [https://www.supercalculator.top/zh-tw/insights/coal-washability-unit-system-0-vs-100-clean-coal-yield](https://www.supercalculator.top/zh-tw/insights/coal-washability-unit-system-0-vs-100-clean-coal-yield)

## 快速執行

```bash
# 用 sample_cases 串聯執行全部算子
node src/run_all.js

# 單一算子（Node，CommonJS）
node -e 'const {calculate}=require("./src/e12-mineral_processing-03-008--ch-2565.js"); console.log(calculate({"mass_130":18,"mass_140":12,"mass_150":3,"mass_160":2,"mass_170":6,"mass_180":9,"ash_130":5,"ash_140":8,"ash_150":12,"ash_160":18,"ash_170":25,"ash_180":40,"separation_density":1.5}, {"mass_130":"kg","mass_140":"kg","mass_150":"kg","mass_160":"kg","mass_170":"kg","mass_180":"kg","ash_130":"%","ash_140":"%","ash_150":"%","ash_160":"%","ash_170":"%","ash_180":"%","separation_density":"g/cm3"}));'

# 單一算子（Python）
python -c "import runpy; m=runpy.run_path('src/e12-mineral_processing-03-008--ch-2565.py'); print(m['calculate']({'mass_130': 18, 'mass_140': 12, 'mass_150': 3, 'mass_160': 2, 'mass_170': 6, 'mass_180': 9, 'ash_130': 5, 'ash_140': 8, 'ash_150': 12, 'ash_160': 18, 'ash_170': 25, 'ash_180': 40, 'separation_density': 1.5}, {'mass_130': 'kg', 'mass_140': 'kg', 'mass_150': 'kg', 'mass_160': 'kg', 'mass_170': 'kg', 'mass_180': 'kg', 'ash_130': '%', 'ash_140': '%', 'ash_150': '%', 'ash_160': '%', 'ash_170': '%', 'ash_180': '%', 'separation_density': 'g/cm3'}))"
```

## 引用與 DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## 授權條款

MIT © TRANSCEND DATA LLC. 詳見 LICENSE。
