[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | **日本語** | [Français](README.fr.md) | [Español](README.es.md)

# 0% 対 100%：同じ浮沈試験計算機、4条件でフルスケールの反差

[![Domain](https://img.shields.io/badge/domain-Chemistry-2563EB)](https://www.supercalculator.top) [![Sub-category](https://img.shields.io/badge/sub-CH-05-0F172A)](https://www.supercalculator.top) [![Zenodo](https://img.shields.io/badge/Zenodo-DOI_10%2E5281%2Fzenodo%2E25479952-blue)](https://doi.org/10.5281/zenodo.25479952) [![Kaggle](https://img.shields.io/badge/Kaggle-DOI_10%2E34740%2Fkaggle%2Fdsv%2F24674451-20BEFF)](https://doi.org/10.34740/kaggle/dsv/24674451) [![HuggingFace](https://img.shields.io/badge/HuggingFace-DOI_10%2E57967%2Fhf%2F12633-FFD21E)](https://doi.org/10.57967/hf/12633)

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

> 上記の 3 つの登録済み DOI から本リポジトリの引用・ダウンロードができます。

**同じ灰分分布のまま、分離密度と質量スケールだけを変えると、理論精炭収率はゼロから満値へ跳ねます。**

| 項目 | 値 |
| --- | --- |
| コンテンツ種別 | `data_trend_report` (trend) |
| 分野 | Chemistry / 化学 (`CH`) |
| サブカテゴリ | Acid-Base & Buffers / 酸碱与缓冲 (`CH-05`) |
| 関連計算ツール | 2 |
| 記事 ID | `TRD-00685` |
| ライセンス | MIT © TRANSCEND DATA LLC |

## 主な結論

> 4条件の理論精炭収率は0%から100%まで開きましたが、単位設定は4条件とも同一です。分岐点は分離密度が最軽密度級1.30 g/cm³を下回るかどうかで、いずれも極端な境界条件の参考値です。

### 本レポートで回答するよくある質問

- **なぜSI条件は0%なのですか？**
- **4条件は本当に異なる単位系を使っていますか？**
- **99.9953% と 100% の差は意味がありますか？**
- **この結果をそのまま選炭工場の設計に使えますか？**

## 数式・パラメータ対応表

### 入力パラメータ

| 計算ツール | 入力キー | 型 | 既定値 | 単位 | 許容単位 |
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

### 出力結果

| 計算ツール | 出力キー | 単位 | 精度 | 主出力 |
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

### 主要数式（src/ の steps から抽出）

| 計算ツール | 数式 |
| --- | --- |
| `e12-mineral_processing-03-008--ch-2565` | — |
| `e7-wafer_fab_equipment-06-004--ch-1914` | `C = w x 10 x rho / M_HF` |
| `e7-wafer_fab_equipment-06-004--ch-1914` | `T(K) = T(C) + 273.15` |
| `e7-wafer_fab_equipment-06-004--ch-1914` | `t(s) = t x 60 (min->s)` |
| `e7-wafer_fab_equipment-06-004--ch-1914` | `D(nm) = D x 1000 (um->nm)` |

## 関連計算ツール一覧

以下の計算ツールは `src/` に外部依存なしの実装として収録されています。

- **[浮沈試験と選別性 · 石炭試料 50 kg · 理論精炭収率計算機](https://www.supercalculator.top/ja/calc/e12-mineral_processing-03-008--ch-2565)** — `CH-2565` / `e12-mineral_processing-03-008--ch-2565`
  - 入力パラメータ: mass_130 (kg), mass_140 (kg), mass_150 (kg), mass_160 (kg), mass_170 (kg), mass_180 (kg), ash_130 (%), ash_140 (%), ash_150 (%), ash_160 (%), ash_170 (%), ash_180 (%), separation_density (g/cm3)
  - 出力結果: clean_coal_yield (%), clean_coal_ash (%), total_mass (kg), near_density_yield (%), float_yield_130 (%)
  - 準拠規格: `EXT12-GBT478` · ソース: `src/e12-mineral_processing-03-008--ch-2565.js`, `src/e12-mineral_processing-03-008--ch-2565.py`
- **[DHF 希フッ酸ウェット洗浄 · 粒子除去効率計算機](https://www.supercalculator.top/ja/calc/e7-wafer_fab_equipment-06-004--ch-1914)** — `CH-1914` / `e7-wafer_fab_equipment-06-004--ch-1914`
  - 入力パラメータ: hf_concentration (wt%), temperature (°C), etch_time (s), particle_diameter (nm), oxide_thickness (nm), megasonic_intensity (W/cm²)
  - 出力結果: particle_removal_efficiency (%), ph_value (-), hf_molarity (mol/L), etch_rate (Å/min), etch_depth (Å), oxide_loss_ratio (%)
  - 準拠規格: `EXT7-SEMIC1` · ソース: `src/e7-wafer_fab_equipment-06-004--ch-1914.js`, `src/e7-wafer_fab_equipment-06-004--ch-1914.py`

## リポジトリ構成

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

## 完全レポート

- 完全レポート (データ比較レポート): [https://www.supercalculator.top/ja/insights/coal-washability-unit-system-0-vs-100-clean-coal-yield](https://www.supercalculator.top/ja/insights/coal-washability-unit-system-0-vs-100-clean-coal-yield)

## クイック実行

```bash
# sample_cases で全計算ツールを連続実行
node src/run_all.js

# 単一計算ツール（Node、CommonJS）
node -e 'const {calculate}=require("./src/e12-mineral_processing-03-008--ch-2565.js"); console.log(calculate({"mass_130":18,"mass_140":12,"mass_150":3,"mass_160":2,"mass_170":6,"mass_180":9,"ash_130":5,"ash_140":8,"ash_150":12,"ash_160":18,"ash_170":25,"ash_180":40,"separation_density":1.5}, {"mass_130":"kg","mass_140":"kg","mass_150":"kg","mass_160":"kg","mass_170":"kg","mass_180":"kg","ash_130":"%","ash_140":"%","ash_150":"%","ash_160":"%","ash_170":"%","ash_180":"%","separation_density":"g/cm3"}));'

# 単一計算ツール（Python）
python -c "import runpy; m=runpy.run_path('src/e12-mineral_processing-03-008--ch-2565.py'); print(m['calculate']({'mass_130': 18, 'mass_140': 12, 'mass_150': 3, 'mass_160': 2, 'mass_170': 6, 'mass_180': 9, 'ash_130': 5, 'ash_140': 8, 'ash_150': 12, 'ash_160': 18, 'ash_170': 25, 'ash_180': 40, 'separation_density': 1.5}, {'mass_130': 'kg', 'mass_140': 'kg', 'mass_150': 'kg', 'mass_160': 'kg', 'mass_170': 'kg', 'mass_180': 'kg', 'ash_130': '%', 'ash_140': '%', 'ash_150': '%', 'ash_160': '%', 'ash_170': '%', 'ash_180': '%', 'separation_density': 'g/cm3'}))"
```

## 引用と DOI

**DOI**: [Zenodo 10.5281/zenodo.25479952](https://doi.org/10.5281/zenodo.25479952) · [Kaggle 10.34740/kaggle/dsv/24674451](https://doi.org/10.34740/kaggle/dsv/24674451) · [HuggingFace 10.57967/hf/12633](https://doi.org/10.57967/hf/12633)

## ライセンス

MIT © TRANSCEND DATA LLC. LICENSE を参照。
