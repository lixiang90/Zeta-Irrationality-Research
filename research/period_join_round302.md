# 第302轮结算 · Γ 值、奇 ζ 和偶 β 能否同时独立

2026-12-13 · [任务](period_join_charter_round302.md) · [联合证明](period_join_proof_round302.md) · [来源对照](period_join_sources_round302.md)

### 结论与边界

采用 OpenAI 的周期轨道定理及奇 ζ 手稿中的相容实现和整系数比较结果，可同时取 π、各素数的实对数、每个奇素数分母的前半组 Γ 值、Γ(1/4)、全部奇 ζ（从 3 起）和全部偶 Dirichlet β（从 2 起）。任一有限子族在代数数域上代数无关。具体例子为
\[
 \pi,\quad\log 2,\quad G=\beta(2),\quad\zeta(3),\quad\Gamma(1/5),\quad\Gamma(2/5).
\]
每个有理 Γ 参数 \(x\) 在固定 π 后对应一列 \((\{ux\}-1/2)_{u\in(\mathbb Z/N)^\times}\)，其中 \(N\) 为公分母。新增自由度等于所选列的有理秩。若采用 OpenAI 库内更强的非平凡 Dirichlet 特征命题及 1-动机周期识别，偶 β 族还在所有普通多重 ζ、正有理点 Γ、π、素数对数生成域的代数闭包上独立，详见[联合证明末节](period_join_proof_round302.md#7-上游还存在一条更强的核验路线)。

* [Γ 复核](period_join_cm_audit_round302.md)从超椭圆曲线的完整周期矩阵导出相对下界。关键是固定混合部分后，联合群中仍有维数 \(\varphi(N)/2\) 的环面作用。反射和乘法给出相同的上界。
* [β 复核](period_join_beta_audit_round302.md)用到普通点 \(i\) 的路径。单块字在洗牌乘积中的最大项给出动机独立性。二进扩张检测与轨道定理将结论传到实际数值。权一按 Kummer 类的素理想赋值单独处理。
* [联合证明 §6](period_join_proof_round302.md)还给出互素半组的模幂检验与容斥公式。例如分母 \(2p\) 在 \(d=\operatorname{ord}_p(2)\) 为奇数时少 \((p-1)/(2d)\) 维。分母 14 的三个 Γ 值单独取时秩为三，固定 π 后只增加二。明确的倍增关系不依赖任何新预印本。

独立复核涵盖 Γ 侧的相对秩、四次分圆侧的换端点、联合证明的权一处理和两个补充判据。另核一手来源。Long–Le Blanc、Dugongue 等的同期稿件已涉及分开的目标，上游库内命题配合经典费马曲线周期即可覆盖合并结果。按**条件推论**结算。本文没有独立认证上游证明，不主张新颖性，也没有改进第301轮的本原分母估计。

### 可重跑的核查

在研究仓库根目录运行以下命令。准备 Lean 输入时使用本机的 openai/math 仓库路径。

~~~powershell
python research/verify_period_join_round302.py
python research/verify_period_join_round302.py 1/14 3/14 5/14
python research/verify_period_join_round302.py --half 62
python research/prepare_period_join_lean302.py E:/codex-build/math
lake env lean -j4 tmp/period302/JointCheck.lean
~~~

[整数检验](verify_period_join_round302.py)逐个验证 \(3\le N\le96\) 的全表秩、Hodge 余特征秩、形式关系空间、互素半组与容斥公式。分母 3、4、5、7 的七列在 420 和 840 上均为秩七。洗牌乘积在总权 0 至 10 的 139 个分拆上得到预期首项及系数。有限检验用于捕捉反例和归一化错误。

[Lean 推论](PeriodJoin302.lean)和[输入生成脚本](prepare_period_join_lean302.py)只读取上游 0a7d702ba75db81ba09de7600adeefcd637588c1 的 Index 与 TrivialIndex 两个模块，核对两份 Git blob。为适配本机 Lean 4.33.1，将上游 4.34.1 的模块头合并，调整公开性修饰及一处条件式重写。生成的本地文件编译成功。以下两项的公理列表均仅含 propext、Classical.choice、Quot.sound。

* PeriodJoin302.joint 从显式给定的全族独立性、底表独立性与各底表元素的代数性，证明底表和奇 ζ、偶 β 的联合独立性。
* PeriodJoin302.betaOverAlgebraic 从显式给定的非平凡特征族独立性，证明所有偶 β 在系数域的相对代数闭包上独立。

没有重编上游完整依赖，也没有把几何输入或 Γ 权表的书面论证计作形式验证。

### 决定

一轮窗口到期关闭。已有覆盖使本轮不计为新的指定数值准入，也不重置长期目标的进展计数。继续前先按计划复盘全部路线，明确哪些目标仍在已知覆盖之外。优先检查更强上游命题的实际证明依赖和范围，避免仅凭改变分母或重新组合常数重开已覆盖的目标。
