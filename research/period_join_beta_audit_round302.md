# 第302轮独立审阅 · 用四次分圆的字基识别全部偶 β

2026-12-13。审查对象是每个有限截断上的任意代数系数多项式，允许跨权抵消。下文把上游预印本当作明确的外部假设。没有复证一般周期轨道定理或运行 Lean。

## 1. 先消除数值坐标混淆

固定 \(i=\sqrt{-1}\) 的正虚嵌入，\(L=2\pi i\)，\(D_n=\mathrm{Li}_n(i)\)，\(R_n=-B_n(1/4)L^n/(2n!)\)，这里 \(B_n\) 是 Bernoulli 多项式。由[傅里叶公式 24.8.3](https://dlmf.nist.gov/24.8.E3) 得
\[
 D_n+(-1)^n\mathrm{Li}_n(-i)=2R_n.
\]
对正指标级数的偶数项和奇数项分别求和，得到
\[
D_n=R_n+
\begin{cases}
-\tfrac12\log 2 & n=1,\\
i\beta(n) & n\ \text{为偶数},\\
-2^{-n}(1-2^{1-n})\zeta(n) & n\ge3\ \text{为奇数}.
\end{cases}
\]
权一直接用主支 \(-\log(1-i)\)，不能在最后一行代入 \(n=1\)。例如 \(D_2=-\pi^2/48+iG\)。每一行的新变量系数均非零。对任意 \(M\)，上式及 \(L=2\pi i\) 是 \(\overline{\mathbb Q}\) 上可逆的三角多项式换元。因此只需控制 \(L,D_1,\ldots,D_M\)，不需把复共轭当作代数操作，也不需分别研究两套 ζ 与 β 的交集。

## 2. 动机代数无关性的独立证明

在 \(F=\mathbb Q(i)\) 上取 \(X=\mathbb P^1-\{0,1,\infty\}\) 从正单位切点 \(0\) 到普通点 \(i\) 的路径。按积分先后次序记 \(A=dt/(1-t)\)、\(B=dt/t\)。每个非空且首字母为 \(A\) 的字唯一分解成
\[
 w=AB^{s_1-1}\cdots AB^{s_r-1},\qquad s_j\ge1 .
\]
沿标准路径的数值为 \(\sum_{0<k_1<\cdots<k_r} i^{k_r}/\prod k_j^{s_j}\)。这是在单位圆内逐次积分后取径向极限的结果，末权为 1 时内层系数为 \(O((1+\log k_r)^{r-1})\)，除以 \(k_r\) 后趋于零且总变差有限，故可用 Abel 极限定理。起点短转弧对首字母为 \(A\) 的字没有贡献，因为半径 \(\rho\) 的初段含至少一个正则微分，贡献至多 \(O(\rho(1+|\log\rho|)^{|w|})\)。

取 \(\mathrm{MT}(\mathbb Z[i,1/2])\)。[Deligne 2010 §6，定理 6.1 证明中 (6.1.4) 后的坐标环基](https://www.numdam.org/article/PMIHES_2010__112__101_0.pdf#page=30) 以及 [Brown ICM §4 第17页第2项](https://arxiv.org/pdf/1407.5165#page=17) 表明，所有 \(I^{\mathfrak m}(w)(L^{\mathfrak m})^a\) 线性无关，其中 \(w\) 如上或为空字，\(a\ge0\)。此处采用 Brown 的字序与标准纤维函子，扩到 \(\overline{\mathbb Q}\) 后使用其 de Rham 识别。Deligne 的求和次序相反，其数值版还要求猜想 5.6。这里只用取值前的基。

按 \(A<B\) 作字典序。对 \(D_{n_j}^{\mathfrak m}=I^{\mathfrak m}(AB^{n_j-1})\) 的任一乘积使用迭代积分 shuffle。展开中所有字都以 \(A\) 开头。最大字是将各块按 \(n_j\) 从大到小直接连接，因为每次放入 \(A\) 后，优先用尽可用的 \(B\) 才能最大，首块必须有最长的 \(B\) 串。逐块归纳，最大字的系数为各长度重数阶乘的乘积。不同块多重集的最大字不同。固定 \(a\) 和总字长，任一非零线性组合中最大首项无法消去。不同 \(a\) 与字长又在上述基中分离。故 \(L^{\mathfrak m},D_1^{\mathfrak m},D_2^{\mathfrak m},\ldots\) 在扩标后的动机周期环内代数无关。每个反设只用有限多个字。

## 3. 从动机到数值需要的输入

取长度 \(\le M\) 的路径函数对象与 \(\mathbb Q(1)\) 直和，生成满张量子范畴，Betti 群为 \(H\)，比较挠子为 \(T\)。所选函数都属于 \(\overline{\mathbb Q}[T]\)，其拉回才是第2节的动机周期。因此后者的无关性也保证前者无关。

1. **相容实现。** [Deligne–Goncharov §§3.4、4.4–4.11](https://arxiv.org/pdf/math/0302267) 与[奇 ζ 预印本的路径构造](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L459-L566) 给出普通端点到切点的处理。可取辅助普通点 \(x=1/2,z=-1\)，用 \(x\) 到 \(i\) 的普通路径和 \(x\) 到切点的路径复合。后者由 \(x\) 处的环路及比值 \(2\) 的 Kummer 路径给出。这里将普通端点从有理点改为 \(F\)-点，普通路径的面映射与相对上同调均在 \(F\) 上定义。只在辅助系统使用额外对象，稠密性检验用原路径对象。核查时须保留 Betti、de Rham、étale 三种实现的对应。
2. **各权的算术检测。** [Deligne–Goncharov §§1.6–1.7](https://arxiv.org/pdf/math/0302267#page=12) 的权一扩张在 \(S\)-单位中。这里单位群为 \(\mu_4(1+i)^{\mathbb Z}\)，用 \(v_{1+i}\) 检测模 \(2^a\) 的 Kummer 类，得到张量 \(\mathbb Q_2\) 后的单射。对所有 \(n\ge2\)，满子范畴的扩张注入 \(H^1_{\rm mot}(F,\mathbb Q(n))\)。[奇 ζ 论文的整系数检测证明](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L931-L1058) 中固定域正是 \(F\)，有限生成及模 \(2^a\) 单射对偶权也适用。此处直接从 \(F\) 开始，不沿用该文对 \(\mathrm{MT}(\mathbb Z)\) 的奇权限制，也不沿用其原范畴的引理结论。取所有 \(a\) 后才得 \(\mathbb Q_2\) 上扩张检测。
3. **群与取值。** 写 \(H=U\rtimes\mathbb G_m\)，\(U\) 幺幂。算术闭包 \(D\) 由分圆特征满投影到 \(\mathbb G_m\)。若 \(D\cap U\) 在 \(U^{\rm ab}\) 中像真，则某个正权上的非零线性泛函消灭该像。它给出的扩张在 \(D\) 上经过环面而分裂，与第2项矛盾。因幂零 Lie 代数由交换化的一组提升生成，得 \(D=H_{\mathbb Q_2}\)。连通性保证有限扩域不改变结果。依[周期轨道定理 7.3](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L3210-L3223)，在相容系统上任一数值关系延及完整比较挠子。若取相反方向的比较矩阵，先取逆再清行列式即可。故数值取值单射。

**审阅边界。** 接受第3节所列外部结果及相容实现时，任意截断的目标超越次数为 \(M+1\)。未发现权一、共轭、shuffle 或跨权抵消的反例。只引用奇 ζ 数值结论、仅知道各单值无理，或仅引用 Deligne 数值张成结论，都不能完成以上推断。与 Γ 的共同独立性另需联合群论证。本审阅不认证上游证明、新颖性或整套形式化。
