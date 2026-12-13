# 第302轮独立复核 · 在固定混合 Tate 周期后计算 Γ 值的秩

2026-12-13。核查对象见[本轮任务书](period_join_charter_round302.md)。本稿从曲线与有理特征空间重新推导，假设 OpenAI 的[周期轨道定理 7.3](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L3210-L3223)成立。只核引入该定理以后的步骤，未复证该预印本或运行形式化验证。这里不主张优先权，相关文献对照另列。

## 1. 结论与反例测试

设 \(V\) 是轨道定理允许的有限相容系统，含 Tate 线 \(\mathbb Q(-1)\) 作为直和因子（必要时添入），经有限扩域后有算术稳定过滤，其分次为 Tate 线的直和。取有理 Betti 基和代数 de Rham 基，写 \(P_V=c_V^{-1}\)，\(K=\overline{\mathbb Q}(P_V)\)。Tate 周期 \(2\pi i\) 保证 \(\pi\in K\)。在上述前提下，对任意整数 \(N>2\) 有

\[
 \operatorname{trdeg}_{K}K\bigl(\Gamma(a/N):1\le a<N\bigr)=\varphi(N)/2. \tag{1}
\]

特别地，对每个素数至多选择一个幂 \(q=p^r>2\)。所有这些 \(q\) 的 \(\Gamma(a/q)\)，其中 \(0<a<q/2,\ (a,q)=1\)，合在一起仍在 \(K\) 上代数无关。这包括同时取任意多个奇素数和 \(4\)。任何多项式只涉及有限多项。若基域取有限系统直和所得各域之并，论证同样逐式成立。

**必须区分所有分数和最简分数。** 在 \(N=14\) 时，分别在 \(1/14,1/7,2/7\) 应用倍增公式后相乘，得到

\[
 \Gamma(1/14)\Gamma(9/14)\Gamma(11/14)=4\pi^{3/2}.
\]

这也是 [Waldschmidt §4.1](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/ZetaValuesRIMS2009.pdf#page=8) 的例子。反射后 \(\Gamma(1/14),\Gamma(3/14),\Gamma(5/14)\) 在 \(K\) 上相关。不能把 (1) 左边任意缩为互素半组，也不能同时把同一素数的低阶和高阶分母全部当作新变量。

## 2. 从一张完整矩阵得到下界所需的数值坐标

令 \(C_N\) 为 \(y^2=1-x^N\) 的光滑射影模型，\(g=\lfloor(N-1)/2\rfloor\)，\(\rho=e^{2\pi i/N}\)。取

\[
 I=\{1,\dots,N-1\}\setminus\{N/2\},\qquad
 \omega_k=x^{k-1}dx/y,\quad k\in I .
\]

在有限分歧点以 \(y\) 为参数，微分正则。奇 \(N\) 在无穷点用 \(x=u^{-2}\)，最低幂为 \(u^{N-2k-1}du\)，随后指数相差 \(2N\)，没有留数。偶 \(N\) 在两个无穷点用 \(x=u^{-1}\)，最低幂为 \(u^{N/2-k-1}du\)，随后指数相差 \(N\)，恰须删掉 \(k=N/2\)。故这些第二类微分给出代数 de Rham 类，\(1\le k\le g\) 给出全纯基。亦可对照 [Gallese–Goodson–Lombardo §2.4](https://arxiv.org/pdf/2405.20394#page=13) 的 Čech 描述，其曲线经代数缩放 \(x\) 同构于此。

令 \(\delta\) 从 \(1\) 经 \(0\) 到 \(\rho\) 走两条半径，取在 \(0\) 时 \(y=1\) 的支，再沿另一支原路返回。令 \(\delta_j\) 为旋转 \(x\mapsto\rho^jx\) 后的闭路，\(0\le j<2g\)。在这两条半径上分别换元得

\[
 P_{jk}=\int_{\delta_j}\omega_k=
 \rho^{jk}(\rho^k-1)\frac{2}{N}
 B(k/N,1/2). \tag{2}
\]

去掉非零列因子后是范德蒙德矩阵，故闭路给出有理同调基，微分给出完整的 \(H^1_{\rm dR}\) 基。仅取全纯形式或仅取开路径不能直接替代这一步。取 \(P_C\) 为 (2)，按积分约定它是逆比较矩阵。

由 [Euler 积分](https://dlmf.nist.gov/5.12.E1)及 [Gamma 函数公式](https://dlmf.nist.gov/5.5) 有

\[
 B(x,1/2)=2^{2x-1}\Gamma(x)^2/\Gamma(2x).
\]

平移 \(2k/N>1\) 的项，\(2k/N=1\) 已排除。于是 \(K(P_C)\subset K(\Gamma(a/N):1\le a<N)\)。奇素数 \(N=p\) 时反射即将右端缩至前 \((p-1)/2\) 项。此处只需域包含。

## 3. 对每个导子分别发现一个方向

旋转在 \(\omega_k\) 上的特征值为 \(\rho^k\)，两两不同。它在 Jacobian 上生成
\(\prod_{d\mid N,\,d>2}\mathbb Q(\zeta_d)\)，维数 \(2g\)，所以 Jacobian 有复乘。这里不要求它单纯。取 \(H^1(C_N)\) 或等价的 Jacobian 一阶上同调。[复乘情形的 Mumford–Tate 定理](https://arxiv.org/pdf/1410.7960#page=1) 将连通二进算术群识别为 Mumford–Tate 环面在 \(\mathbb Q_2\) 上的基变换。对偶并不影响维数。该识别也可与 [Emory–Goodson 命题 3.3](https://arxiv.org/pdf/2004.10583#page=6) 的奇素数情形交叉核对。

在分圆域分裂后的对角基中，Hodge 余特征可按整体取负或交换共轭的约定写为 \(h(k)=\mathbf1_{k<N/2}\)。Mumford–Tate 环面是容纳该余特征的最小有理环面，故其维数为 \(D=(\mathbb Z/N)^\times\) 作用下 \(h\) 的平移张成空间的秩。这里先取有理余特征空间，再复化计算秩。因 \(h(k)+h(-k)=1\)，只可能出现平凡特征和奇特征，每个在单个向量生成的空间中至多贡献一维。

任取奇 \(\chi\) 模 \(N\)，记其本原特征为 \(\psi\)，导子为 \(f>2\)。限制到坐标 \(k=(N/f)a,\ a\in(\mathbb Z/f)^\times\)，相应傅里叶系数在非零常数和共轭意义下为 \(S=\sum_{1\le a<f/2}\psi(a)\)。设 \(T=\sum_{a=1}^{f-1}a\psi(a)\)。由本原奇特征的 [\(L(1,\bar\psi)\) 公式 (3)](https://people.math.harvard.edu/~elkies/M229.22/l1x.pdf#page=2) 和 Dirichlet 非消失定理，\(T\ne0\)。

- 奇 \(f\) 时，按 \(a\mapsto 2a\bmod f\) 重排，\(fS=(\psi(2)^{-1}-2)T\ne0\)。
- 偶 \(f\) 时本原性给出 \(4\mid f\)，且 \(\psi(1+f/2)=-1\)，否则特征从模 \(f/2\) 降下。将 \(a,a+f/2\) 配对得 \(T=-fS/2\)。

故每个奇特征都出现。由此整个环面 \(T_C\) 维数为 \(1+\varphi(N)/2\)。由杯积 \(H^1\otimes H^1\to\mathbb Q(-1)\) 得到满的乘子 \(\nu:T_C\to\mathbb G_m\)，故 \(\dim\ker\nu=\varphi(N)/2\)。此计算在有理环面上进行，无须假设不同素数的**局部**二进分圆域线性不交。

## 4. 必须固定混合周期的每个坐标

对 \(V\oplus H^1(C_N)\) 应用轨道定理。有限直和与有限扩域均允许，见[相容系统定义](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L3365-L3396)。令连通联合群为 \(J\)，它满射到 \(T_C\)，因为投影的代数群像闭，有限扩域保持连通分量。Tate 线与曲线杯积的乘子相同，若改选 \(\mathbb Q(1)\) 则互逆，核相同。这些等式在二进实现成立，由定理的有理下降，在复标量上仍成立。

任取 \(t\in\ker\nu(\mathbb C)\)，提升为 \((h,t)\in J(\mathbb C)\)。Tate 乘子为 1 时 \(h\) 在过滤的所有分次上恒等，故 \(h\) 幺幂。该性质可在二进端用特征多项式表达后下降，无须过滤本身下降。环面元 \(t\) 半单，取联合元素的乘法 Jordan 分解，闭线性代数群包含其半单部分，因而 \((1,t)\in J(\mathbb C)\)。

任何 \(K\) 上的多项式关系 \(F(P_C)=0\) 都可将系数写成 \(P_V\) 的有理式并清分母。对联合矩阵应用轨道定理，再限制到 \((1,t)\)。分母保持原非零数值，所以 \(F(tP_C)=0\)。此轨道维数为 \(\varphi(N)/2\)，因为 \(P_C\) 可逆，左平移无稳定子。由 \(K\) 上代数轨迹基变换到 \(\mathbb C\) 后包含整个轨道，

\[
 \operatorname{trdeg}_{K}K(P_C)\ge\varphi(N)/2. \tag{3}
\]

该论证无需将混合系统的总超越次数上界假定为它的算术群维数。单凭联合矩阵的总超越次数下界作减法可能误用。对奇 ζ，论文的 [\(V_n\) 及矩阵系数](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L391-L444) 和[相容性应用](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L1125-L1148)提供所需对象。对 β 则须另验相应实现与混合侧坐标的独立性，本节不替代该步骤。

## 5. 反射与乘法给出相同上界

取形式有理向量空间 \(E_N\)，生成元 \(e_x\) 的下标为 \(0<x<1,\ Nx\in\mathbb Z\)。商去

\[
 e_{1-x}=-e_x,\qquad
 e_x=\sum_{j=0}^{\ell-1}e_{(x+j)/\ell}
 \quad(x=a/d\text{ 最简},\ \ell\text{ 素数},\ \ell d\mid N).
\]

这些关系在将 \(e_x\) 送往 \(\Gamma(x)\) 的乘法类时成立，目标为 \((\mathbb C^\times/K^\times)\otimes_{\mathbb Z}\mathbb Q\)。反射因子为 \(\pi/\sin(\pi x)\)，乘法因子为 \((2\pi)^{(\ell-1)/2}\ell^{1/2-x}\)，均代数于 \(K\)，在目标中消失。特别是 \(\ell=2\) 时只需 \(\sqrt{\pi}\) 代数于 \(K\)，不要求它已在 \(K\) 中。见 [Gauss 乘法公式](https://dlmf.nist.gov/5.5.E6)。

只在形式空间上令 \(D\) 作用为 \(e_x\mapsto e_{\{ux\}}\)。这保留反射关系，并置换乘法关系中全部原像。无需假定 \(D\) 作用在数值域上。复化后反射只留下奇特征。固定奇特征 \(\chi\) 及其导子 \(f\)，在其特征空间记 \(v_d\) 为 \(e_{1/d}\) 的投影。若 \(f\nmid d\)，稳定子上 \(\chi\) 非平凡，故 \(v_d=0\)。若 \(f\mid d\)，则最简 \(e_{a/d}\) 的投影为 \(\psi(a)v_d\)。对 \(\ell d\mid N\) 且 \(f\mid d\)，有

\[
 \begin{cases}
 v_d=\ell v_{\ell d},&\ell\mid d,\\
 (1-\psi(\ell)^{-1})v_d=(\ell-1)v_{\ell d},&\ell\nmid d .
 \end{cases} \tag{4}
\]

第二行中恰一个 \(1+jd\) 被 \(\ell\) 整除，约分后在模 \(d\) 的分子为 \(\ell^{-1}\)。其余分子都与 \(\ell d\) 互素。由小导子向上递推，只需除以 \(\ell\) 或 \(\ell-1\)，不除以可能为零的 \(1-\psi(\ell)^{-1}\)。于是每个奇特征空间由 \(v_f\) 生成，\(\dim_{\mathbb Q}E_N\le\varphi(N)/2\)。

选取一组由实际下标生成的有理基。任一其他下标与基的有理关系清为整数后，相应 Γ 值的某个非零整数幂是基值的 Laurent 单项式乘一个代数于 \(K\) 的常数。故全域超越次数至多为基的大小，结合 (3) 得到 (1)。所有不等式必须取等，每个奇特征各占一维，每组由原符号选出的基都给出代数无关的 Γ 值。复特征只用于计算有理矩阵的秩，此处未将复数当作 Γ 值的幂指数。该结论不涉及未经饱和的整数关系格或指定多项式理想的生成元。

## 6. 任意有限组的提取

任一符号子集的有理秩恰为相应数的相对超越次数。取其中极大线性无关集，扩充为 \(E_N\) 的基给下界，清分母给上界。因而在固定分母 \(N\) 只取互素半组时，秩为满足以下条件的奇特征数

\[
 \psi(\ell)\ne1\quad\text{对每个素数 }\ell\mid N,\ \ell\nmid f.
\]

这是 (4) 对 \(v_N\) 的非消失判据。取若干互素的素数幂 \(q>2\)，令 \(N\) 为其乘积。每个 \(q\) 的半组张成分量恰对应所有导子 \(f\mid q\) 的奇特征，提升时满足 (4) 第一行。维数为 \(\varphi(q)/2\)，与所选个数相等。不同 \(q\) 的这些分量互不相交，因奇特征导子大于二。由此证明第 1 节的同时性。在应用于 ζ 和 β 时，若已知混合侧所列数在代数数上代数无关，取任意有限关系，将 Γ 视为变量，其系数落在 \(K\)，便可排除整个关系。
