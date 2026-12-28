# 0% vs 100%: One Washability Calculator, Four Runs, a Full-Scale Spread

> [English](#english) | [简体中文](#简体中文) · [https://www.supercalculator.top/insights/coal-washability-unit-system-0-vs-100-clean-coal-yield](https://www.supercalculator.top/insights/coal-washability-unit-system-0-vs-100-clean-coal-yield)

## English

**Same ash distribution, only separation density and mass scale changed — clean coal yield jumps from zero to full.**

> **Key takeaway**: Clean coal yield swings from 0% to 100% across four runs, yet all four use identical metric units. The real switch is whether separation density falls below the 1.30 g/cm³ lightest fraction; treat every run as an extreme boundary reference.

## The headline

One [washability calculator](https://www.supercalculator.top/calc/e12-mineral_processing-03-008--ch-2565), four reproducible runs, and a clean coal yield that moves from **0%** to **100%** — a full **100-percentage-point** spread. But the `units` objects are identical across all four runs: `kg`, `%`, and `g/cm³`. The 'unit system' angle is the editorial axis, not the causal driver.

## Four runs

| Run | Separation density (g/cm³) | mass_130 (kg) | Clean coal yield (%) | Status |
|---|---:|---:|---:|---|
| SI | 1.18 | 255,000 | 0 | critical |
| Engineering | 1.48 | 430,000 | 99.9953 | safe |
| Imperial label | 1.84 | 640,000 | 100 | safe |
| Mixed | 2.14 | 815,000 | 100 | safe |

## The real threshold: 1.30 g/cm³

All runs share the same ash distribution (5%, 8%, 12%, 18%, 25%, 40%), with the lightest density fraction at 1.30 g/cm³. When `separation_density = 1.18`, the cut point sits below the lightest fraction, every particle reports to sink, and yield is zero. At 1.48 and above, most mass floats and yield converges to ~100%. The 0% vs 100% contrast is a **threshold crossing**, not a unit conversion.

## Extreme boundary reference

`mass_130` ranges from 255,000 to 815,000 kg, far above the 50 kg sample framing; separation densities of 1.18 and 2.14 g/cm³ sit outside the usual 1.3–1.8 g/cm³ window. Treat all four as **extreme boundary references**, especially the SI run's 0%.

## Reproduce it

Open the [calculator](https://www.supercalculator.top/calc/e12-mineral_processing-03-008--ch-2565), keep the ash distribution fixed, and vary only `separation_density` and `mass_130`. For the wet-clean counterpart, see the [DHF wet clean calculator](https://www.supercalculator.top/calc/e7-wafer_fab_equipment-06-004--ch-1914).

## Bottom line

A dramatic 100-point visual gap, driven by one density threshold — not by unit labels. Check separation density against the lightest fraction before reading yield.

## FAQ

### Why is the SI run 0%?

Separation density 1.18 g/cm³ is below the lightest fraction at 1.30 g/cm³, so all particles report to sink and clean coal yield is zero. This is a threshold boundary, not a unit error.

### Did the four runs actually use different unit systems?

No. All four `units` objects are identical: kg, %, and g/cm³. The difference comes from `separation_density` and `mass_130`, not from unit conversion.

### Is the 99.9953% vs 100% gap meaningful?

It is only 0.0047 percentage points, a numerical convergence at the same scale. It should not be read as an engineering performance difference.

### Can these results be used directly for plant design?

No. `mass_130` reaches 255,000–815,000 kg, which is an extreme stress test. Industrial design needs representative coal samples and a full washability curve.

---

## 简体中文

**同一套灰分分布，只改分选密度与质量量级，理论精煤产率就从归零跳到满值。**

> **核心结论**：四组参数的理论精煤产率从 0% 到 100%，但四组单位字段完全一致；真正的分水岭是分选密度是否低于最轻密度级 1.30 g/cm³。所有组均为极端工况边界参考。

## 一眼看懂

同一台[浮沉试验与可选性计算器](https://www.supercalculator.top/zh-cn/calc/e12-mineral_processing-03-008--ch-2565)，四组可复现参数，理论精煤产率从 **0%** 跳到 **100%**，极差整整 **100 个百分点**。但把四组 `units` 字段摊开看，它们完全一致：质量用 `kg`、灰分用 `%`、分选密度用 `g/cm³`。换句话说，标题里的「单位制/量纲口径差异」是选题轴标签，不是本次数值差异的因果解释。

## 四组结果

| 组别 | 分选密度 (g/cm³) | mass_130 (kg) | 理论精煤产率 (%) | 状态 |
|---|---:|---:|---:|---|
| SI 国际单位制 | 1.18 | 255,000 | 0 | critical |
| 工程常用单位 | 1.48 | 430,000 | 99.9953 | safe |
| 英制单位 | 1.84 | 640,000 | 100 | safe |
| 混合口径 | 2.14 | 815,000 | 100 | safe |

## 真正的分水岭：1.30 g/cm³

四组共享同一套灰分分布（5%、8%、12%、18%、25%、40%），最轻密度级为 1.30 g/cm³。当 `separation_density = 1.18` 时，分选密度低于最轻密度级，所有颗粒都进入沉物，理论精煤产率归零；当分选密度抬到 1.48 及以上，绝大多数质量落在 1.30 密度级，产率迅速逼近 100%。因此 0% 与 100% 的反差，本质是**分选密度是否跨过最轻密度级阈值**，而不是单位换算。

## 极端工况边界参考

`mass_130` 在 255,000–815,000 kg 量级，远超「煤样 50kg」的常规试验口径；`separation_density` 的 1.18 与 2.14 g/cm³ 也分别落在常规分选密度 1.3–1.8 g/cm³ 的两侧。四组均应标注为**极端工况边界参考**，尤其 SI 组的 0% 是阈值穿越后的边界值，不宜直接外推为工业产率预测。

## 如何复现

打开[计算器](https://www.supercalculator.top/zh-cn/calc/e12-mineral_processing-03-008--ch-2565)，保持灰分分布不变，仅调整 `separation_density` 与 `mass_130`，即可复现 0 → 99.9953 → 100 → 100 的阶梯。若关注湿法清洗场景，可对照[湿法清洗与药液浓度计算器](https://www.supercalculator.top/zh-cn/calc/e7-wafer_fab_equipment-06-004--ch-1914)。

## 结论

这是一次「标签很戏剧、因果很朴素」的对比：**100 个百分点的视觉反差，来自一个密度阈值，而不是单位制。** 对工程读者，先检查分选密度与最轻密度级的关系，再谈产率。

## 常见问题

### 为什么 SI 组是 0%？

分选密度 1.18 g/cm³ 低于最轻密度级 1.30 g/cm³，所有颗粒进入沉物，理论精煤产率为 0。这是阈值边界，不是单位换算错误。

### 四组真的用了不同单位制吗？

没有。四组 `units` 字段完全相同，均为 kg、%、g/cm³；差异来自 `separation_density` 与 `mass_130` 的取值，而不是单位制。

### 99.9953% 和 100% 的差别有意义吗？

仅 0.0047 个百分点，属于同一量级的数值收敛，不应解读为工程性能差异。

### 这些结果能直接用于选煤厂设计吗？

不能。`mass_130` 达 25.5 万–81.5 万 kg，属于极端压力测试；工业设计需使用代表性煤样与完整可选性曲线。

---

Full report / 完整报告: [https://www.supercalculator.top/insights/coal-washability-unit-system-0-vs-100-clean-coal-yield](https://www.supercalculator.top/insights/coal-washability-unit-system-0-vs-100-clean-coal-yield)
