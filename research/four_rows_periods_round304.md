# 第 304 轮独立核查 · CM 周期与本原奇特征

固定上游 [OpenAI/math 0a7d702](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean)，Lean 4.34.1。以下说明[周期证明](../lean304/FourRows/Periods.lean)中需要额外验证的桥梁，以及独立于上游的[傅里叶引理](../lean304/FourRows/Fourier.lean)。

## 共同系数域

令 $K$ 为几何纯周期域与 $F_1$ 的交。这里要证明的是 $\pi\in K$，且对每个非整数 $x\in\mathbb Q$ 有某个 $n>0$ 满足 $\Gamma(x)^n\in K$。后一个结论足以在两侧扩大系数域，无需假定 $\Gamma(x)$ 本身在交中。

1. 对一动机实现 $X$，几何性由 OneGeometric 给出。若 $X$ 纯，则借助权分解的穷尽性和 Exhausts.semipure_iff 得到半纯性。因此比较矩阵的各项同时落在两个周期域。Tate 对象给出 $2\pi i$。两个域均含代数数，故也含 $\pi$。
2. [CMData.Eigenperiod](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Exponential/CM/Data.lean#L70-L74) 提供阿贝尔簇 $A$ 的实际万有向量扩张 $U$、代数线性形式 $\omega$ 和扩张上的有理周期向量 $v$。选标架时保留这个 $U$，借 RealizationGood.complete 补足 de Rham 基。由 [RAPI](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MixedTate/AV/RAPI.lean#L137-L152) 得到权 $-1$ 的一动机实现。
3. 取 $v$ 投到 $A$ 的有理周期坐标 $z$。比较矩阵给出的 $w=\mathrm{dr}(Pz)$ 仍为有理周期，并与 $v$ 同投影。这里必须使用 [VecExt.bijective_dQ](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MixedTate/AV/ExtExp.lean#L176-L181) 在有理周期格上的单射，才能得 $w=v$。于是 $\omega(v)=\sum_i(\sum_j P_{ij}z_j)\omega(b_i)$ 属于 $K$。
4. 乘法类的有理张成可用 [MClass.mem_span_iff_pow_mem](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Exponential/MClass.lean#L286-L290) 清分母。GammaLabels.gamma 把所需 Γ 值送入这个张成，另可用 mclass_mem_alg 直接得代数性。符号、分子和权标签不参与此步。

## 本原奇特征的张成

对 $d>0$，$U=(\mathbb Z/d)^\times$，令 $c_\chi=\sum_{u\in U}f(u)\chi(u^{-1})$。字符正交性给出 $\varphi(d)f=\sum_\chi c_\chi\chi$。代换 $u\mapsto-u$ 消去偶特征。若 $\chi$ 的导子 $c\ne d$，取素数 $p\mid d/c$，则 $c\mid d/p$，所以 $\chi$ 从 $d/p$ 提升。只要 $f$ 与来自每个相邻层 $d/p$ 的任意拉回函数配对为零，其余非本原项也都为零。这一步允许 $p^2\mid d$，没有平方自由假设。

## 核验范围

- 在 lean304 下构建 FourRows.Fourier 成功。对 mem_span_primitive_odd 及 mem_span_primitive_odd_of_proper 的公理打印均只显示 propext、Classical.choice、Quot.sound。前者只要求相邻层，后者接受全部真因子条件。这里对 $f$ 的消失条件仍由调用方证明。
- 独立输出目录中先编译含 RAPI、ExtExp、CM.Data、Monomial、EPSpec、Gamma 在内的 83 个上游模块。以纯一动机矩阵项及 Tate 周期属于给定域为前提，检验了 eigenperiod_mem、gamma_power_mem、gamma_pureOne 的证明。
- 再加入 OneField、OneKummer、Semipure 等，累计 109 个上游模块。在同一局部检验中，通过了比较矩阵项与 Tate 周期的域归属证明，合并得到 π 属于两个域、Γ 的某个正幂属于交、Γ 在两个域上分别代数。这里保留的前提是 ExpTheory、RealizationTheory、OneKummerTheory、GammaLabels，以及任意几何谓词 $g$ 满足 IsOneMotivic ≤ $g$ 和其对象权分解穷尽。参数化合并命题 gamma_joint 的公理打印只有上述三项。临时检查文件在本机 tmp/periods304/Joined.lean。
- 参数化检验不承担上游装配项的内核验证。完整无前提命题以同一工程中 FourRows.Periods 的实际构建与公理打印为准。旧 4.33.1 的试编译遇到 API 和缓存版本差异，没有计入 4.34.1 的通过范围。
