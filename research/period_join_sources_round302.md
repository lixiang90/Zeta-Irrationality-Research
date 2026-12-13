# 第302轮独立来源审阅 · 已有覆盖与权一检验

2026-12-13，上海时间。按两个数值问题及其合并检索了 OpenAI 本地原件、公开 GitHub、arXiv 和 Hexagon。重点复核下列陈述的对象、系数域与假设。未重编整个 Lean 工程，未独立验证上游长证明，不作穷尽性或优先权保证。

## 1. 需要修正的范围判断

OpenAI [发布记录](https://github.com/openai/math/blob/main/history.md#december-12-2026) 和两篇手稿的版本说明仍列本轮所用的 12 月 11 日版。查到的主分支提交为 [0a7d702b](https://github.com/openai/math/commit/0a7d702ba75db81ba09de7600adeefcd637588c1)，与本地来源一致。未见该批周期轨道或奇 ζ 手稿的撤回或修订通知。[周期轨道定理 7.3](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L3210-L3223) 要求相容实现。[Family 382 说明](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/382.md) 明说通用轨道定理未列入 Comparator 目标。仅核对其公开目标会漏掉一条直接覆盖 β 的上游定理。

**在同一提交的 Lean 证明源码中找到了比本轮第二目标更广的独立性陈述。**

- [CommonPeriodFields.lean 第403–416行](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Proofs/CommonPeriodFields.lean#L403-L416) 给出无外加参数的 `MixedTate.DirichletOverOne.assembled` 及证明项。[OverOne](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MixedTate/OverOne.lean#L13-L17) 和 [Dirichlet/Over](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MixedTate/Dirichlet/Over.lean#L12-L14) 给出两项。第一项是所有下列值在 $F_1$ 上代数无关。第二项是非平凡特征对应的子族在 $F_1$ 与普通多重 ζ 值域的合成域上代数无关。
- [Index](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MixedTate/Dirichlet/Index.lean#L24-L47) 的对象是 $n\ge2$、正导子、本原特征、$\chi(-1)=(-1)^{n-1}$ 的复数 $L(n,\chi)$。导子 1 的[特化](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MixedTate/Dirichlet/TrivialIndex.lean#L16-L37) 恰为 $\zeta(2j+3)$。导子 4 的[非平凡特征](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MixedTate/Dirichlet/Index.lean#L96-L156) 在奇数 $2r+1$ 上为 $(-1)^r$，故含每个 $\beta(2m)$。文件显式核配 Catalan 级数。相反奇偶性的特殊值不在该族中。
- [OneField](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MixedTate/OneField.lean#L20-L40) 的 $F_1$ 为代数数上 1-动机比较矩阵条目生成域。[OneKummer](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MixedTate/OneKummer.lean#L15-L32) 给出对数域包含关系，故 $\pi,\log 2\in F_1$。两数自身的代数无关性另需输入，例如 [NumericalPeriods](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MixedTate/NumericalPeriods.lean#L16-L25) 所列结论。
- [Dirichlet/Proof](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MixedTate/Dirichlet/Proof.lean#L190-L241) 的做法是按权及特征选取域导子，使其消去系数域和其余各项，只在指定项非零。[上一步](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MixedTate/Dirichlet/Velocity.lean#L81-L100) 处理单位根处多对数。此处核查为源码阅读，不据此声称整个依赖树已在本机通过内核复算。

## 2. 旧结果能覆盖到哪一步

- Long 与 Le Blanc，[Hexagon 2612.01535v1](https://hexagonmath.org/2612.01535v1)，2026-12-13，[式 (1.2)](https://hexagonmath.org/pdf/2612.01535v1#page=2) 明列 $\pi,e,\Gamma(1/5),\Gamma(2/5)$、所有奇 ζ 与素数对数。[§9.1、命题 9.1、定理 9.2](https://hexagonmath.org/pdf/2612.01535v1#page=23) 既扣除共享 Tate 维数，也给任意有理 Γ 列的角色秩和联合超越次数。完整定理另用该文定理 1.1 的假设。奇素数分母半组由其角色计算覆盖，异素数的奇特征空间可按中国剩余定理分别投影。该文的普通周期域上指数结论本身不判定域内的 β 关系。另见 Zhang [2612.01560v1](https://hexagonmath.org/2612.01560v1) 的素数对数与奇 ζ 条件结论。
- [Dugongue 的分圆笔记](https://github.com/Dugongue/MathProofs/blob/26084a4328270fcbdd93b76298d0399bbb9c437f/DecemberTheoremsAndApplications/Cyclotomic.md#L1-L21) 已明确列出本轮第二族和四次分圆基，并在[末段](https://github.com/Dugongue/MathProofs/blob/26084a4328270fcbdd93b76298d0399bbb9c437f/DecemberTheoremsAndApplications/Cyclotomic.md#L63-L73) 给出字的最大洗牌项及数值三角变换。作者标记换端点的相容性论证仍待审查。Ryan 的 [2026-12-12 条件预印本](https://github.com/jackryan225/broadhurst-deligne-periods/blob/0f195538ceb45a68e566f08d4930be872397d34c/paper/broadhurst-deligne.tex#L127-L177) 给出由分圆群胚生成的范畴之周期映射单射及若干级别的基。Ryan 在文末把涉及 Catalan 的独立性列为后续问题，不能把 Dugongue 的显式结论归给 Ryan。

**合并两族的最短来源检验。** 取奇素数 $p$ 和 Fermat 曲线 $x^p+y^p=1$。当 $1\le j\le p-2$ 时，$dx/y^{p-j}$ 正则，从 $(0,1)$ 积到 $(1,0)$ 得 $B(1/p,j/p)/p$。对这段弧施以 $(1-\sigma_x)(1-\sigma_y)$，其中两变换分别以本原 $p$ 次单位根旋转一坐标，得到闭链。积分乘上非零代数因子 $(1-\zeta_p)(1-\zeta_p^j)$。经 Jacobian 的一阶周期识别，这些 Beta 积分属于 $F_1$。末项 $j=p-1$ 由反射公式也属于 $F_1$。于是

\[
\prod_{j=1}^{p-1}B(1/p,j/p)=\Gamma(1/p)^p\in F_1.
\]

由同一递推，每个 $\Gamma(k/p)$ 均代数于 $F_1$。这里仅需代数性，无须断言 $\Gamma(k/p)\in F_1$。代数无关性在扩张系数域至其代数扩张后保持。因此若采用上述 Lean 陈述，第一项可向已独立的 $\pi,\log 2,\Gamma$ 添加全部奇 ζ 和偶 β。或者对 Long–Le Blanc 的 Γ、对数、奇 ζ 结论用第二项添加全部偶 β。完整联合表虽未在所查文献中逐字找到，数学范围已可由上游结果组合覆盖。两条路线均不支持把该表计作首次突破。

## 3. 另核权一及高权的适用条件

权一不应照搬高权的有限生成论证。由 [Deligne–Goncharov 的 Kummer 实现](https://arxiv.org/pdf/math/0302267#page=12)，在 $F=\mathbb Q(i)$ 取有限个有理独立的 $x_j\in F^\times\otimes\mathbb Q$，清分母后视为 $F^\times$ 元素。若其 2 进 Kummer 类的 $\mathbb Q_2$ 线性组合为边界，先乘 2 的幂使系数 $b_j$ 与边界原像均整。逐个模 $2^a$，Kummer 正合列给出 $\prod_j x_j^{b_j\bmod 2^a}\in (F^\times)^{2^a}$。逐有限素点取赋值并取极限，得到 $\sum_j b_j v_{\mathfrak p}(x_j)=0$。高斯整数单位群有限，因此有限支撑的赋值矩阵在 $\mathbb Q$ 上满列秩，同一非零子式在 $\mathbb Q_2$ 上仍非零。故全部 $b_j$ 为零。

对 $n\ge2$，[奇 ζ 论文引理 4.1 的证明](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L943-L1058) 从 $F_0=\mathbb Q(i)$ 的整动机群出发。用于扩大后的范畴，需验证到该域混合 Tate 范畴是满嵌入、各扩张确有[相容整实现](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L579-L595)。原引理的字面量词只及原范畴。此项审查不代替换端点、整个有限图及上游轨道定理的证明。
