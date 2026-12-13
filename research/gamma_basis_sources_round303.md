# 第 303 轮独立来源核查 · 分母相容的 Γ 整指数表达

核查日为 2026-12-13。按[本轮任务书](gamma_basis_charter_round303.md)查所有整除层、实数取值和最后的平方根。**分母相容的奇部整基有直接先例。** 数值独立性需另用周期定理。下文的整指数表达均允许非零实代数数因子，不保证该因子有理或属于指定的分圆域。

## 最接近的原文

Marc Conrad 的 [1997 年博士论文，定理 2.2.14](https://perisic.com/marc/PUBL/thesis.pdf#page=70) 允许按每个约数单独选择局部基，再合并。当 $4\mid N$ 时，把 2 和 4 合并为一块。[定理 4.2.3 及 §4.3，式 (167)–(180)](https://perisic.com/marc/PUBL/thesis.pdf#page=99) 明确给出了奇部。记 $G=(\mathbb Z/N)^\times$，$s(G)=\sum_{u\in G}u$，$I$ 为全部分数 Stickelberger 元 $\theta_N(a)$ 张成的整数群。令 $\omega=s(G)$（奇 $N$）或 $s(G)/2$（偶 $N$）。该文选取

$$
 W(N)=\bigcup_{d\mid N} W_d,\qquad
 [d,a]\longmapsto\theta_N(aN/d)\pmod{\mathbb Z\omega}
$$

为 $I/\mathbb Z\omega$ 的整基。$W_d$ 的选择只依赖 $d$。奇素数 $p$ 取 $1\le a\le(p-1)/2$，$W_4=\{[4,1]\}$，$W_1=W_2=\varnothing$。其余块按 §2.1.2、式 (177)–(179) 的局部选择和中国剩余定理构造。[式 (181)–(188)](https://perisic.com/marc/PUBL/thesis.pdf#page=103) 在 $N=45$ 中保留 $7/15$，还保留 $4/9,7/9$。其[期刊论文预印本 §6](https://www.perisic.com/marc/PUBL/art2prep.pdf#page=18) 也指出奇部的同构，细节见博士论文。

取 $\theta_N(a)$ 的坐标为 $\{-ua/N\}$，对 $0<a<N$ 扣去常数 $1/2$ 就是 $1/2-\{ua/N\}$。另一符号约定只改变奇投影的整体符号。[引理 4.2.2 和式 (165)–(166)](https://perisic.com/marc/PUBL/thesis.pdf#page=98) 证明 $I\cap\mathbb Qs(G)=\mathbb Z\omega$，商无挠、秩 $\varphi(N)/2$。所以该投影在商上给出所需**整数格**的同构。若采用别的局部规则，仍须核验各块的整基性质。只比较秩不能排除有限指数。

## 从整数格到实际 Γ 值

[Bae–Gekeler–Yin，定理 6.1、6.2 和推论 4.2](https://www.math.uni-sb.de/preprints/preprint15.pdf) 给出归一化 Γ 的奇分布与 Koblitz–Ogus 充分条件。文中允许取 $\sqrt{2\pi}/\Gamma$，在非零复数模代数数的乘法群中，取逆即得 $\Gamma/\sqrt\pi$ 的类。也可直接用 [Deligne §8.10 所述 Koblitz–Ogus 结果](https://mathweb.tifr.res.in/~eghate/Deligne.pdf#page=28)，在公分母 $\operatorname{lcm}(2,N)$ 添入 $1/2$ 项，使各单位行的未中心化分数部分之和为零。因此若中心化列满足 $v_x=\sum_b c_bv_b$，$c_b\in\mathbb Z$，则对 $0<x,b<1$

$$
 \Gamma(x)=A_x\pi^{(1-\sum_b c_b)/2}\prod_b\Gamma(b)^{c_b},
 \qquad A_x\in\overline{\mathbb Q}\cap\mathbb R_{>0}.
$$

正性来自实际取值。整数自变量另用阶乘处理。此表达无条件成立。商群无挠，故形式关系中的二阶挠元不强迫对基中 Γ 值再开方。该论证本身不证明基中数值代数无关。

由式 (165)–(166)，奇 $N$ 时上式 $\pi$ 的指数总为整数，偶 $N$ 时至多半整。保留 $\Gamma(1/2)$ 即可直接使用 $\sqrt\pi$。即使删掉该点，每个偶 $N\ge6$ 仍有

$$
 \frac{\Gamma(1/N)\Gamma(1/2+1/N)}{\Gamma(2/N)}
 =2^{1-2/N}\sqrt\pi.
$$

故在 $\pi$ 与所选 Γ 联合代数无关的前提下，这一层不可能一律只用它们的整指数。否则上式平方会给出 $\pi$ 指数奇偶矛盾。$N=4$ 删去 $1/2$ 后用反射即可。

## 相邻文献与优先权边界

- [Kubert，定理 1.8](https://www.numdam.org/article/BSMF_1979__107__179_0.pdf#page=6) 处理普通分布的自由基。[符号上同调论文](https://www.numdam.org/item/10.24033/bsmf.1892.pdf#page=10) 与 [Anderson §§1、5](https://arxiv.org/pdf/math/9710225) 处理二阶挠元及函数域推广。应用于实 Γ 的关键补充见上引 Bae–Gekeler–Yin。普通分布的基不能直接作为奇商的基。
- [Sinnott 1978](https://annals.math.princeton.edu/1978/108-1/p05) 和 [Kučera 1992 的两篇论文](https://www.math.muni.cz/~kucera/seznam.html) 本次只核到书目。实际用到的分数群、去挠同构和基可核 [Kučera 2016 §6](https://www.impan.pl/shop/publication/transaction/download/product/91658#page=21) 及 [Bernard–Kučera，式 (4)–(7)、定理 2.2、2.4、2.5](https://arxiv.org/pdf/2109.13329#page=6)。后文式 (11) 对删除互素整块及纯素幂塔有效。其混合分母在 $45$ 层由整块 $9,5$ 组成，不能保留 $15$ 层的 $7/15$。这只说明该选法的限制，Conrad 的式 (180) 已解决同时相容。
- [Vidūnas，引理 3.3 及其后说明](https://arxiv.org/pdf/math/0403510#page=8) 已在 Γ 语言中给出任意固定 $N>2$ 的标准方程生成数 $\varphi(N)/2$，并指出只取既约分子半组会在 $20,24,30,60$ 等分母失败。具体表达还扩至 $120$。[Rivoal–Roques §3 的猜想 1、2](https://rivoal.perso.math.cnrs.fr/articles/algcoef.pdf#page=9) 区分了 Koblitz–Ogus 充分性、Rohrlich 逆向与多项式版本。
- 2026-12-13 的 [Long–Le Blanc，命题 9.1、定理 9.2](https://hexagonmath.org/pdf/2612.01535v1#page=23) 在所列上游假设下按权矩阵计算任意有限 Γ 列及奇 ζ、素数对数等的超越次数。偶 β 可另按[上一轮核到的 Dirichlet 定理](period_join_sources_round302.md)接入。上一轮用的欧拉积分连乘 $\prod_{j=1}^{d-1}B(1/d,j/d)=\Gamma(1/d)^d$ 对任意 $d\ge2$ 成立，逐项递推即覆盖所有分子。

本次未查到在同一篇文章中逐字列出全部四族并同时给出上述整指数规则的结果。相容整格、Γ 商的代数性和在所列上游前提下的数值独立性均有现成来源或直接推导，不据此主张新数值突破。
