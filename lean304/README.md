# 四类特殊值的联合代数无关性

**核验结果（2026-12-14）**　[联合独立定理和非零多项式推论](FourRows.lean)已在同一工程编译通过。联合定理没有外加前提。[公理报告](verification.txt)列出这两项和一般参数判据的实际类型，以及 13 项检查的公理依赖，均只有 `propext`、`Classical.choice`、`Quot.sound`。[π 与全部选定 Γ 值的子定理](FourRows/PiGamma.lean)和[单独报告](gamma-verification.txt)也可分别复核。

本工程使用 Lean 4.34.1、[OpenAI/math 固定提交](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean)与 [Mathlib 固定提交](https://github.com/leanprover-community/mathlib4/tree/d13f23b723b8a846827a245b89c10fc7d3f11612)。[总命题](FourRows.lean)直接写出以下复数族。底域是复数中有理数的代数闭包。

$$
\left(\zeta(2n+3),\ \beta(2n+2),\ \log p,\ \pi,\ \Gamma(a/d)\right)_{
  n\ge0,\ p\text{ prime},\ (d,a)\in B}.
$$

这里每行各自独立编号，不按笛卡儿积重复。β 是 Dirichlet β。函数参数按复数解释，对数从实对数嵌入。Γ 使用[第303轮的整张表](../research/gamma_basis_proof_round303.md#2-实际选取规则)。选择条件由 [Table.lean](FourRows/Table.lean) 的 `Point`、`CRT.offered` 定义。它只读分子、分母、素因子和中国剩余坐标，不读任何秩测试或特殊值。以 $p$ 为奇素数时，$1/p,\ldots,((p-1)/2)/p$ 全部保留。第一个合成分母例子是 $1/4$。整数还原与生成域二次扩张仍见原文，超出本工程总定理的断言范围。

## 复核方法

从本研究仓库的 `lean304` 子目录运行，另准备含上述提交的 openai/math 本地 Git 仓库。Python 只用标准库。生成步骤读取固定 Git 对象，在隔离目录导出 4,054 个 OAI 模块，检查 Git 树、逐文件对象、汇总 SHA-256、工具链及 9 个依赖版本，拒绝覆盖有改动的既有源码。上游许可证一同导出。

~~~sh
python prepare.py /path/to/math --low-memory --mathlib-cache
python verify.py --weights
python verify.py --gamma
python verify.py
~~~

`--mathlib-cache` 可省略，届时由 Lake 从源码构建缺少的依赖。初次构建可能需要数小时，需预留磁盘和内存。编译产物不提交。`verify.py` 默认设置 `LEAN_NUM_THREADS=1`，已有环境变量时沿用原值。该参数控制 Lake 的并发量。上游 OAI 模块的 Lean 进程另用 `-j1 -DElab.async=false -M13500` 串行检查，内存参数是软限制。本项目使用 `.lake/pinned` 作为依赖目录。Mathlib 的缓存会把部分辅助包解压到默认路径，脚本在请求缓存时将对应构建文件复制到使用中的包目录。

### 此次验证使用的上游源码

本机内核检查涉及大型定义展开时超出可用内存。`--low-memory` 仅调整导出副本。原始 Git 仓库只读，4,044 个文件逐字节保留。其余 10 个文件的差异和复核范围如下。

1. 省去 [PPOmegaAction.lean 第 68–82 和 91–97 行](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Deep/Absolute/PPOmegaAction.lean#L68-L97) 的 `trunc_preserves` 和 `snTruncate_zero` 两条完整声明，未添加替代声明。实际用到的 [ComparisonProof.lean](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Deep/Absolute/ComparisonProof.lean#L57-L130) 自行证明带显式类型转换的 `logTruncate_zero` 和 `logTruncate_preserves`。这里不声称已验证那两个未使用的声明。
2. [PPProjective.lean](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Deep/Absolute/PPProjective.lean#L27-L66) 的 `openView` 与 `openView_snJ` 先在一般层理论上应用 `Piece.view`、`Piece.view_over`，再特化到对数 de Rham 复形。[新增的两条声明](adapt/HyperView.lean.in) 一条是透明定义，一条是有证明的引理。保持所有原声明的类型，`openView` 展开辅助定义后与原值定义相等。
3. 省去 [ChartModel.lean 第 164–168 行](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Deep/Relative/ChartModel.lean#L164-L168) 未引用的 `toBundle_apply`，保留 `toBundle` 的定义、一般公式 `wrapped_apply` 和自然性证明 `wrapped_nat`。本次没有验证 `toBundle_apply`。
4. [Fiber](adapt/Fiber.patch) 与 [MixedLog](adapt/MixedLog.patch) 分步证明层系数与上同调比较的相容性，先在一般图表上验证自然变换和常数映射，再传到具体几何对象。
5. [Evaluation](adapt/Evaluation.patch) 把重索引的比较分为传输和实际求值的相容性。
6. [MarkMarkerSpread](adapt/MarkMarkerSpread.patch) 分开处理标记和仿射基的相容性，统一写出立方体与基胞类型，再组装整模型。
7. [UnitComparison](adapt/UnitComparison.patch) 在一般微分空间上定义对数类。单位比较中的中间等式使用显式传输，直接给出 `witness_single` 所需的等式。原来的单独引理 `sn_matches` 改由私有证明提供，最终的 `witness_unit` 和 `TateCalculation.assemblyStep` 保持原来的类型。
8. [RelayEval](adapt/RelayEval.patch) 和 [Reflect](adapt/Reflect.patch) 的两组比较引理使用透明的恒等映射 `asCoeffs304`，显式地从对数 de Rham 上同调转到层系数给出的上同调。在一般族上证明重索引与限制相容，然后再代入具体的 p 进底域。两处 `ticket` 保留原定理类型。

[七份补丁的校验值](adapt/proofs.json)列出应用前后各文件的 SHA-256。`upstream.sha256` 记录固定提交的原始文件哈希。`verify.py` 在构建前重新检查文件集、清单和每个文件，只接受原始版本或 [prepare.py](prepare.py) 中固定的上述版本。若要尝试逐字节原版，另用干净目录省略 `--low-memory`，注意该版本在本机出现过严重内存压力。

- [AuditWeights.lean](AuditWeights.lean) 审核整张表的独立性和一般系数域推论。最后一条等价式按定义检查下标和实际值。这个测试可以先于大型几何证明构建完成。
- [AuditGamma.lean](AuditGamma.lean) 独立检查 [π 与原表全部 Γ 值](FourRows/PiGamma.lean)的联合代数无关性。该子工程只导入 1,726 个未经修改的 OAI 模块。
- [Audit.lean](Audit.lean) 审核完整命题及关键中间定理。[verify.py](verify.py) 要求每条指定声明均有公理输出，且只允许 `propext`、`Classical.choice`、`Quot.sound`。仅有条件定理的公理报告无法证明其前提。须结合[总命题的类型和证明项](FourRows.lean)阅读。

## 为什么不同分母之间不会相互抵消

令 $C_x(g)=\operatorname{cycFrac}(g,x)-1/2$，其中 $g$ 遍历代数数域的自同构。假设存在一个非零有限关系。选出其非零系数中的最大分母 $d$，再选其中单独位置数目最多的一项 $a$。单独位置是奇素数或 4 的局部坐标中特别保留的那个位置。使用 $d!$ 只为了同时容纳所有较小分母。

1. [分圆作用](FourRows/Cyclotomic.lean) 将这些列在单位群上的值写为 $\{ux\}-1/2$。对导子恰为 $d$ 的本原奇特征 $\chi$，[特征投影](FourRows/Projection.lean)消灭所有分母 $e<d$ 的列，包括 $e\nmid d$ 的情形。理由是非零投影会迫使提升后的特征经模 $e$ 分解，因而其导子整除 $e$。
2. 同分母上的特征系数是分子处的特征值，乘一个不为零的常数。[非零证明](FourRows/Nonvanishing.lean)用线性插值余项证明 $\zeta(0,x)=1/2-x$ 的所需范围，再对逆特征使用函数方程及 $L(1,\chi)\ne0$。[傅里叶展开](FourRows/Fourier.lean) 与 [提取引理](FourRows/Extract.lean) 把特征推广为一切奇函数，只需它在每个 $d/p$ 的约化纤维上和为零。
3. 在分子和它的负元中选出符合取向规则的代表，仍记作 $a$。这只可能改变奇函数取值的符号。[局部选择](FourRows/Local.lean) 为每个保留坐标 $a_p$ 在同一约化纤维中找出一个已删位置 $c_p$。在单位群上取
$$
H_a(u)=\prod_{p\mid d}
  \left(\mathbf 1_{u_p=a_p}-\mathbf 1_{u_p=c_p}\right),\qquad
f_a(u)=H_a(u)-H_a(-u).
$$
   [纤维消去](FourRows/Fiber.lean) 用一个单位平移把正负两项配对，同时保留其他坐标。[坐标单射](FourRows/Coordinates.lean) 和[取向](FourRows/Words.lean)处理 $a$ 与 $d-a$。
4. [分离引理](FourRows/Separation.lean) 证明 $H_a(a)=1$。若有成对位置，$H_a(-a)=0$。若全是单独位置，选取规则要求坐标数奇，故 $H_a(-a)=-1$。在不同的已选字 $b$ 上，若 $H_a(-b)\ne0$，则 $b$ 的单独位置必须严格增多。第一处成对位置的正侧规则排除了单独位置不变的可能性。于是 $f_a$ 恰能分离所取非零项。
5. [Full.lean](FourRows/Full.lean) 将该泛函作用于原关系得到矛盾。结论适用于全部有限支撑。另从[有限有理权筛选](FourRows/Selected.lean)得到 `selected_eq_offered`，证明筛选不改变原表。没有用有限计算替代普遍量词。

## 从权向量到数值

| 模块 | 作用 |
| --- | --- |
| [Gamma](FourRows/Gamma.lean) | 用 CM 分次、标签单射和 Γ 标签公式，把 π 与 Γ 的联合代数无关等价地化为上面的列独立性。 |
| [Periods](FourRows/Periods.lean) | 在纯几何周期域 $P$ 与一动机周期域 $F_1$ 的交中实现 CM 特征周期。π 属于交，每个所需 Γ 的某个正整数次幂也属于交。 |
| [Logs](FourRows/Logs.lean) | 以任意有限个素数作为 Kummer 标记，用几何比较和分次交定理证明所有素数实对数在 $P$ 上代数无关。 |
| [Dirichlet](FourRows/Dirichlet.lean) | 实例化一般 Dirichlet 全族在 $F_1$ 上的独立性，并证明各素数对数属于 $F_1$。复用 [PeriodJoin302](../research/PeriodJoin302.lean) 对导子 1 与 4 的特化。 |
| [Tower](FourRows/Tower.lean) 与 [Joint](FourRows/Joint.lean) | 先在 $P$ 的相对代数闭包上接入对数，再在 $F_1$ 的相对代数闭包上接入奇 ζ 和偶 β。没有要求这两个周期域彼此包含。 |

[joint_iff_finite_matrices](FourRows/Joint.lean) 也允许更换 Γ 下标。其余各行保持不变，Γ 参数可以是任意一族非整数有理数。四行联合代数无关的充要条件是对每个有限指标集、每个正公分母 $N$，中心化权矩阵在 $\mathbb Q$ 上满列秩。矩阵的行是模 $N$ 的可逆剩余类，每类一行。

上游的主要定理通过导入使用。上面说明了低内存副本与原始源码的全部差异。独立研究贡献的范围是参数选择、跨分母分离和把数值输入合并到同一命题，相关先例见[来源核查](../research/gamma_basis_sources_round303.md)。本地构建与上游各个挑战的独立重放是不同检查。
