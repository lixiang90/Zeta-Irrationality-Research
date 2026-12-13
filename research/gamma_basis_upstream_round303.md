# 第303轮 · Γ 权、Kummer 对数与 Dirichlet 值的上游证据

2026-12-13。依[本轮任务书](gamma_basis_charter_round303.md)核对 [OpenAI/math 固定版本 0a7d702](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1)。下文区分源码中的命题、外部构建记录和本次书面推论。**已找到足够的上游数学输入，可以用它们替换[第302轮](period_join_proof_round302.md)的四次分圆路径推广。全分母的相容整基选择仍须另证。**

## 1. 已见到哪一级核验

[官方 382 范围说明](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/382.md#L14-L46)列出 π 与全部素数对数、π 与全部奇 ζ 两个独立的 Comparator 目标。它们各自的结论不能直接合并。这里用的是更深层的声明。

[MIT 网站上的独立核验记录](https://math.mit.edu/~drew/schanuel/)固定同一提交前缀、Lean 4.34.1 和 Mathlib d13f23b7。查看时总状态仍标 running。九项挑战的解答和依赖共 5,993 个仓库模块，隔离构建完成，零错误、零 panic，九项挑战的导出检查通过。14 条目标的公理报告限于 propext、Classical.choice、Quot.sound，包含 ComplexLogarithms。[实际构建清单](https://math.mit.edu/~drew/schanuel/logs/modules.txt)列有 Proofs.CommonPeriodFields、EulerPi、ExponentialIndependence、ExponentialPi、GeometricPeriodFields 及 JointPeriods。它们确有外部编译记录。逐模块独立重放受内存限制，leanchecker 和 lean4lean 分别完成 1,896、1,177 个。Γ 标签、HComparisonTheorem 和 DirichletOverOne 均未单列为这 14 条目标，未取得它们各自的公理清单或独立导出重放结果。网页所说的 14 个 sorry 警告来自挑战题面。

本地仅作源码核查。按上述固定版本的 lean 目录，以 git ls-tree 与 git cat-file --batch 读取 Git 对象，识别模块导入并递归去重。九个挑战 JSON 的 solution_module 合并复得 5,993 个模块。以 Proofs.CommonPeriodFields、ExponentialIndependence、ExponentialPi、EulerPi 为根，含根各为 3,665、1,550、1,726、803 个，合并 4,020 个 OAI 模块。外部 Lean 和 Mathlib 未纳入此扫描。原文未见 sorry、sorryAx、mkSorry、native_decide。剔除常规注释后未见独立的 admit、axiom、unsafe、ofReduceBool、ofReduceNat。五个 opaque 声明 ezAwF、awEzF、interimChoice、interimProj、evalBundle 均有赋值。此为导入图加文本筛查，未在本机重编，也未据此断言每个声明的内核依赖。

## 2. Γ 标签直接给出秩与整数格判据

[EPSpec 第 18、69–73、97–104、165–181 行][ep]给出了三个可分开检查的命题。其闭合证明项分别在 [ExponentialIndependence][ei] 与 [ExponentialPi][epi]。记 $k=\overline{\mathbb Q}$。对非零复数，[mclass][mc] 把乘积变为和，核恰为 $k^\times$。$C$ 表示类属于 CM 空间的非零数，标签 $L$ 是在此空间上单射的有理线性映射。[Tate 标签][cm]为常数 1，故 $L[\pi]=1$。

1. GammaLabels.gamma 对任意非整数有理数 $x$ 给出 $\Gamma(x)\in C$，且 $L(\operatorname{mclass}(\Gamma(x)))(g)=1-\{ux\}$，其中 $g$ 在相应单位根上取 $u$ 次幂。[证明项的特化][special]与该式一致。若 $N$ 是公分母，分圆伽罗瓦群为 $U_N$，故这些行恰好遍历所有单位。
2. Labels.trdeg_eq 给出任意有限 CM 表在 $k$ 上的超越次数等于标签的有理列秩，实际推导见 [EPBasic][basic]。写 $h(x)=\Gamma(x)/\sqrt\pi$，则 $L[h(x)]=\tfrac12-\{ux\}=-C_X(u,x)$。这些列对 $u\mapsto-u$ 为奇，和常数列直和。故加 π 后的 Γ 表秩为 $1+\operatorname{rank}_{\mathbb Q} C_X$。$x=1/2$ 的归一化列是零，正整数点的 Γ 值另由阶乘处理。
3. LatticeCriterion 允许取指数参数 $0$。由标签单射，对 $0<x<1$ 及 $Y\subset(0,1)\cap\mathbb Q$ 有
$$
 h(x)\in k(h(y):y\in Y)
 \iff C_x\in\sum_{y\in Y}\mathbb Z C_y .
$$
右边直接给出整指数 Laurent 单项式乘以非零代数因子。对未归一化值，若 $C_x=\sum n_yC_y$，则
$$
 \Gamma(x)\in k^\times\,\pi^{(1-\sum n_y)/2}\prod_y\Gamma(y)^{n_y}.
$$
若所选列有理独立，系数唯一。加入 π 后要使指数全为整数，须且只须 $\sum n_y$ 为奇数。一般有理秩判据本身不给整格指数，也不给跨分母相容选择。

## 3. 对数与 Γ 的混合关系

上游 [PiAndPrimeLogs][log] 的[证明项][euler]给出 $(\pi,\log p:p\in R)$ 在 $k$ 上独立。[HComparisonTheorem][arch] 的[闭合证明项][geo]对几何 Hodge 系统给出 [HComparison][core]。按 [Generic 和 torsor 的定义][tors]，比较矩阵 $P$ 满足
$$
 \overline{\{P\}}^{\,k}=P\operatorname{MT}(\mathbb C).
$$
这里闭包取 $k$ 系数方程。以下给出书面拼接，避免把只考察 $\log 2,\log 3$ 的样例当作全部素数。

取有限个素数的 Kummer 系统和 Fermat 曲线 $s^N+t^N=1$ 的光滑射影模型的一阶上同调作直和。Kummer 块可以写为
$$
 P_L=\begin{pmatrix}2\pi i&(\log p)_{p\in R}\\0&I\end{pmatrix}
$$
（[任意有限标记的几何实现][frames]及[矩阵][shape]）。其 $k$ 闭包在可逆矩阵内恰是所有同形矩阵，左上元素任意非零，右上行任意。联合群保持直和，向此块的投影含全部平移，因为投影像是闭代数子群，而投影后的轨道包含上述闭包。Fermat 块的 Mumford–Tate 群在环面内。事实上 $\mu_N^2$ 作用给出有理 Betti 自同构，一阶复上同调由互异的一维特征空间组成，分别对应 $a,b\not\equiv0,\ a+b\not\equiv0\bmod N$。全纯部分取 $a,b\ge1,\ a+b<N$，其余取共轭。Mumford–Tate 群与这些自同构交换。

将任意平移提升到联合群，取其乘法 Jordan 分解的幺幂部分。它仍保留该平移，在环面上恒等。右乘使对数移动任意向量，保持 $2\pi i$ 和整块 Fermat 周期不动。因此若有以这些固定数生成域为系数的非零对数多项式关系，清分母后便在所有平移上为零，矛盾。故对数对该域代数无关，且可把系数域再作代数扩张。

## 4. DirichletOverOne 确切覆盖什么

按 [F1][f1]、[OverOne][one]、[DirichletOver][over]、[DLIndex][idx]，第一分量断言所有 $n\ge2$、正导子、本原特征且 $\chi(-1)=(-1)^{n-1}$ 的 $L(n,\chi)$ 在全部 1-动机周期域 $F_1$ 上联合代数无关。第二分量对非平凡特征还可把多重 ζ 域并入系数域。[CommonPeriodFields 第 403–416 行][cpf]给出无外部参数的 DirichletOverOne.assembled，由 [Dirichlet/Proof 第 231 行起][dir]使用三角导子判据。[PolylogVelocityTheorem][vel] 的六个输入 FreeLine、GeometricGeneric、HComparisonTheorem、ShortF1、PathConjugates、Hoffman.Realization 均在装配处明确传入。导子 1 的平凡特征和导子 4 的奇特征分别给出奇 ζ 与偶 β。

[Kummer 结论][kum]及[装配项][kumass]给出 $2\pi i,\log p\in F_1$。对 $1\le j\le N-2$，
$$
 B(1/N,j/N)=N\int_0^1 t^{j-N}\,ds,\qquad t=(1-s^N)^{1/N}.
$$
这是 Fermat 曲线的全纯微分积分。对弧取两个独立旋转差的乘积，端点抵消，积分乘以 $(1-\zeta_N)(1-\zeta_N^j)\ne0$。故 Beta 值属于其雅可比周期域，包含于 $F_1$。最后 $j=N-1$ 用反射公式。连乘 $j=1,\ldots,N-1$ 得 $\Gamma(1/N)^N$，再由同一递推得到全部 $\Gamma(a/N)$ 代数于上述 Fermat 周期和 π 生成的域，也代数于 $F_1$。这里不要求 $F_1$ 含有这些根本身。

所以在采纳上述上游命题及经典几何解释下，先用第 2 节求秩，再用第 3 节加入素数对数，最后由本节加入奇 ζ 和偶 β，即得第302轮式 (1)。这条替代证明没有使用对四次分圆切点的推广。本份独立核查没有运行 Lean。协调者另在 [GammaBasis303.lean](GammaBasis303.lean) 核验了从 Beta 积分的代数性到 Γ 代数性、再由分层独立性假设到四行联合独立的蕴含。几何识别、指定整数基及其完整性均未在本轮作 Lean 验证，亦不据外部挑战核验声称新的独立数值定理。

[ep]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Exponential/Fields/EPSpec.lean#L18-L181
[ei]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Proofs/ExponentialIndependence.lean#L197-L201
[epi]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Proofs/ExponentialPi.lean#L155-L164
[mc]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Exponential/MClass.lean#L27-L70
[cm]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Exponential/CM/Data.lean#L141-L146
[special]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Exponential/Fields/EPSpecial.lean#L203-L218
[basic]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Exponential/Fields/EPBasic.lean#L191-L245
[log]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Exponential/Headline.lean#L51-L53
[euler]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Proofs/EulerPi.lean#L11-L14
[arch]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MumfordTate/G/ArchTheorem.lean#L20-L25
[geo]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Proofs/GeometricPeriodFields.lean#L1755-L1758
[core]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MumfordTate/G/CoreDefs.lean#L26-L29
[tors]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Groups/RSys/Defs.lean#L257-L264
[frames]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MumfordTate/Example/Frames.lean#L60-L64
[shape]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MumfordTate/Example/Shape.lean#L90-L130
[f1]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MixedTate/OneField.lean#L20-L40
[one]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MixedTate/OverOne.lean#L13-L17
[over]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MixedTate/Dirichlet/Over.lean#L12-L15
[idx]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MixedTate/Dirichlet/Index.lean#L24-L51
[cpf]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Proofs/CommonPeriodFields.lean#L403-L416
[dir]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MixedTate/Dirichlet/Proof.lean#L231-L241
[vel]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MixedTate/Dirichlet/Velocity.lean#L91-L103
[kum]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MixedTate/OneKummer.lean#L13-L32
[kumass]: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Proofs/CommonPeriodFields.lean#L430-L435
