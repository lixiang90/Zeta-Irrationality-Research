# Zeta Irrationality Research

ζ 与 Dirichlet L 函数特殊值无理性的研究档案，包含方法总结、证明尝试、计算证书、原始文献和 Lean 形式化资产。

**第304轮（2026-12-14）**　Lean 4.34.1 已检查 π、所有素数实对数、第303轮相容参数表中的全体 Γ 值、所有大于 1 的奇整数处的 ζ 值与所有正偶整数处的 Dirichlet β 值，在复代数数域上联合代数无关。该结论涵盖任意有限支撑的非零多项式。[总定理](lean304/FourRows.lean) · [13 项公理报告](lean304/verification.txt) · [复核步骤与上游适配](lean304/README.md) · [第304轮结算](research/four_rows_round304.md)

本次把 OpenAI/math 固定版本中的 Γ 标签、周期域与 Dirichlet 定理的证明项接入同一工程，消去了第303轮推论所列的额外前提。此处的数学结论属于上游结果与本项目选取定理的推论。已有覆盖下的形式化不计作长期研究目标所要求的新数值定理。此前 ζ(5) 的本地桥接仍作为独立基线保留。

第303轮（2026-12-13）给出了跨所有分母相容的 Γ 参数选取、整数消元与显式函数方程。该轮的 Lean 证明只验证了带前提的推论。[第303轮结算与复盘](research/gamma_basis_round303.md) · [证明与选取规则](research/gamma_basis_proof_round303.md) · [精确还原程序](research/verify_gamma_basis_round303.py) · [上游核验范围](research/gamma_basis_upstream_round303.md)

第302轮研究了有理点 Γ、奇 ζ、偶 Dirichlet β 和素数对数的联合代数关系，给出互素半组的模幂判据。[第302轮结算](research/period_join_round302.md) · [联合证明](research/period_join_proof_round302.md) · [已有覆盖](research/period_join_sources_round302.md)

此前的行列式路线见[第301轮结算](research/odd_cube_dyadic_round301.md)。成对正投影使矩阵在模 2 下保留一半秩，反序后模 \(2^k\) 平方为零，全部系数的准确公因数为 \(2^{kN}\)。同一规则在有理反设下清掉实际分母后最终恰为 1，尚无矛盾。[二处提升](research/odd_cube_dyadic_lift_round301.md) · [本原值判别](research/odd_cube_dyadic_limit_round301.md)

## 从哪里开始

| 阅读目标 | 入口 |
| --- | --- |
| 各方向已经证明什么、还缺什么 | [研究方向与成果](docs/RESEARCH_DIRECTIONS.md) |
| 尝试为什么成功或失败 | [成败教训](docs/LESSONS.md) |
| 方法演变与当前停止条件 | [研究历程](docs/HISTORY.md) |
| Lean 证明的实际状态 | [形式化资产](docs/FORMALIZATION.md) |
| 数据恢复、证书复核与 Lean 构建 | [复现指南](docs/REPRODUCIBILITY.md) |
| 原始论文、版本与阅读地图 | [文献指南](docs/BIBLIOGRAPHY.md) · [文献库](literature/README.md) |
| 恢复当前目标、路线与下一命题 | [当前STATE](research/STATE.md) · [长期goal](docs/RESEARCH_GOAL.md) |
| 最新研究结算与宏观选择 | [第301轮素数2的高阶整除](research/odd_cube_dyadic_round301.md) · [第300轮跨素数多层同步约分](research/odd_cube_sync_round300.md) · [第299轮行列式共同约分与复盘](research/odd_cube_content_round299.md) · [第298轮通用线性修正](research/odd_cube_linear_round298.md) · [第297轮两个高位与整段实际降秩](research/odd_cube_two_high_round297.md) · [第296轮全部大素数的本原费用](research/odd_cube_high_tail_round296.md) · [第295轮六段深层约分](research/odd_cube_second_layer_round295.md) · [第294轮双混合方向与外带分母](research/odd_cube_two_direction_round294.md) · [第293轮混合多项式与实际降秩](research/odd_cube_mixed_round293.md) · [第292轮全奇权正积分](research/odd_cube_round292.md) · [第291轮权七突破口与秩一平移](research/zeta7_opportunities_round291.md) · [第290轮连续零系数及复盘](research/zeta7_symbol_contact_round290.md) · [第289轮八层共同整除与实际分母](research/zeta7_polynomial_content_round289.md) · [第288轮纯权七正矩](research/zeta7_contact_round288.md) |
| 其他长期研究也可复用的组织方法 | [持久工作协议](docs/LONG_RESEARCH_WORKFLOW.md) |

## 研究成果概览

| 方向 | 已有成果 | 主要限制 |
| --- | --- | --- |
| ζ(5) 基线 | 固定上游绝对版桥接；论文镜像的部分中间证明 | 镜像仍有占位证明，与绝对版分开核算 |
| ζ(7) Gram 与整数格 | 正性、局部整除、饱和格和部分完整参数族排除 | 没有同一整数输出的无界负净指数 |
| 固定混合值 3ζ(3)+ζ(5) | 正 Gram、完整 content、部分子空间族统一下界 | 有限尺度排除不覆盖全部构造 |
| 对数矩与 Padé | 真实渐近、无穷非零接口、完整 gcd 与正测度接口 | 未闭合完整本原算术成本与解析衰减 |
| 二重对数与积分族 | CDT 定理的具体无理性、独立性和关系分类推论 | 未确认全球首次性，不指定新的单个 L 值 |
| 奇数权 ζ/L 与 holonomy | 真实周期触发、整数坐标、函数秩、全前缀预算和域障碍 | 同一函数族的严格数值矛盾尚缺 |
| CM、Fricke、χ−8 与混合周期 | 真实投影、全叶审查、整模型、内容减费和停止证书 | 各自仍缺净余量、适用定理或实际非零性 |
| 动机、K₂ 与相对周期 | 结构辨识及固定投影机制的严格排除 | 尚未转化为完整数值分离证书 |
| ζ(2)+2G 的增长极点正 Gram | 全尺度纯空间、完整内容及真实Euler–Newton实处改进 | 完整净上界仍正，裸非负下界和负净率未付；窗口到期 |
| 4β(5)−3β(4) 的 Abel 正配对 | 完整投影、实际非零、全头清整及阶乘/二处实际内容 | 全尺度裸下界仍负，完整净upper仍正；一轮已到期 |
| χ−8 四分点连续双Hahn | 正平方余项、精确裸率、全头清整与真实分母桥，二处分母全消 | 安全净率仍正，完整共同内容未付；窗口到期 |
| χ−8 双余类 Markov | 所有既约分母均为奇数，完整分子与分母上有可量化的奇素数共同整除 | 实际分母仍缺与线性误差指数匹配的上界 |

## 仓库结构

```text
docs/                 阅读总览、成果、教训与复现说明
research/             技术证明、审阅、数学脚本和计算证书
literature/           原始论文、网页快照、阅读范围与历史清单
Zeta5Irrational/      本地 ζ(5) 论文镜像与绝对版桥接
Zeta5-mo271/          固定上游参考源码及原许可证
Zeta7Formal/          ζ(7) 形式化探索及保留的 Apery 资产
archives/             可恢复历史记录及原始资产清单
scripts/              数据恢复、公理检查和完整性检查工具
lakefile.toml         根 Lean 项目配置
lake-manifest.json    固定依赖版本
```

技术稿保留原有路径，便于追溯证书。旧稿属于历史证据；判断现状时优先读总结及稿件开头的状态更正。[研究目录](research/README.md)按路线提供技术入口。

## 快速检查与复现

仓库检查只需要 Python 3 标准库：

```bash
python scripts/check_repository.py
python scripts/research_state.py check
```

较大的计算 JSON 以同路径 `.json.gz` 保存，原路径、字节数与 SHA-256 见 [资产清单](archives/asset-manifest.json)。运行依赖这些数据的旧验证器前按需恢复：

```bash
python scripts/restore_assets.py --path research/zeta35_plucker_p12_certificate.json
# 或恢复全部大数据
python scripts/restore_assets.py --all
```

根项目固定 Lean `v4.33.1`。已安装 elan/lake 时：

```bash
lake exe cache get
lake build
lake env lean scripts/FormalizationAudit.lean
```

最后一条检查绝对版桥接的公理依赖；镜像中的 `sorry` 不代表绝对版目标依赖它。本次整理未重新全量构建 Lean。ζ(7) 的完整工程尚未闭合，参数问题与构建范围见 [形式化说明](docs/FORMALIZATION.md)。

## 证据与后续投入

数值定理、全尺度书面证明、有限精确证书、条件判据和探索实验分别记录。函数独立性不直接给端点数值独立性；安全费用上界不足不等于方法不可能；一个来源的实侧或非零资产不能免费移给另一个来源。

当前目标、稳定窗口、停止范围与复盘计数只在 `research/program.json` 维护，STATE由工具生成。上下文压缩后先读STATE，再沿命题证据恢复；组织和局部no-go不能替代新的数值定理。

原有关闭链继续保留，完整净预算改善不自动延长期限。276还明确了当前证书的瓶颈：即使费用全部约掉，正的裸实处包络也不足以给数值反证；下一步需要改变真实实率的证据。来源、尺度、全部有理头和本原规范保持一致，旧信用不重复扣除。见[276结算](research/growing_pole_primitive_round276.md)。

## 来源与许可

上游源码、第三方文献与项目原创笔记的权属分别保留。本仓库不以统一许可证重新授权全部论文。引用与再分发前请查看 [来源说明](docs/THIRD_PARTY_NOTICES.md)及原件许可。归档、散列核验与数学审定是不同事项。
