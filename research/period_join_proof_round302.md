# Γ 值、奇 ζ 与偶 Dirichlet β 的联合超越次数

第302轮，2026-12-13。[任务与范围](period_join_charter_round302.md) · [Γ 侧独立推导](period_join_cm_audit_round302.md) · [四次分圆侧独立推导](period_join_beta_audit_round302.md) · [文献对照](period_join_sources_round302.md)

**条件性研究结果。** 假设下述 [O] 与 [Z] 的外部输入成立。本文不声称独立认证其证明或取得优先权。特别是两个分开的目标已有同期条件性文稿。这里给出对两组取直和后，能否出现新混合关系的判据。

## 1. 数值结论

令 \(k=\overline{\mathbb Q}\subset\mathbb C\)。取奇数集合 \(J\subset\{3,5,\ldots\}\)，偶数集合 \(B\subset\{2,4,\ldots\}\)，素数集 \(R\) 以及 \(X\subset\mathbb Q\cap(0,1)\)。四个集合均有限，允许为空。令
\[
 \beta(s)=\sum_{j=0}^{\infty}\frac{(-1)^j}{(2j+1)^s},\qquad
 K=k\bigl(\pi,(\log r)_{r\in R},(\zeta(j))_{j\in J},(\beta(b))_{b\in B}\bigr).
\]
取 \(X\) 的任一公分母 \(N\ge3\)，以 \(u\in U_N=(\mathbb Z/N)^\times\) 为行、\(x\in X\) 为列，取有理矩阵
\[
 C_X(u,x)=\{ux\}-\tfrac12 .
\]
花括号表示小数部分。换公分母不改变秩，在两者的公倍数上比较，单位群满射只会重复行。

**条件定理。** 在第 2 节的输入下有
\[
 \boxed{\displaystyle
 \operatorname{trdeg}_k K\bigl(\Gamma(x):x\in X\bigr)
 =1+|R|+|J|+|B|+\operatorname{rank}_{\mathbb Q} C_X .}
 \tag{1}
\]
具体而言，所有奇素数 \(p\) 的 \(\Gamma(a/p)\)（\(1\le a\le (p-1)/2\)）、\(\Gamma(1/4)\)、\(\pi\)、所有素数的实对数、所有奇 ζ（从 3 起）和所有偶 β 联合代数无关。无限族的断言逐个有限子族理解，包括任意跨权多项式。若选的是任意分母的 Γ 数值，须按矩阵计算，不能只计数。

例如，\(\pi,\log 2,G,\zeta(3),\Gamma(1/5),\Gamma(2/5)\) 的超越次数为 6，其中 \(G=\beta(2)\) 是 Catalan 常数。另有 \(1,\zeta(2),G\) 在 \(k\) 上线性无关，\(\zeta(2)\pm2G\) 均超越，因为 \(\zeta(2)=\pi^2/6\)。这些推论走周期路线，不提升第301轮行列式的估计。


## 2. 输入、文献地位与第一个子问题

* [O] OpenAI，[Monodromy and algebraic relations among periods，定理 7.3](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L3210-L3223)及[相容系统定义](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L3365-L3396)。数域点的相容系统有 Betti 到 de Rham 的比较矩阵 \(c\)。二进算术像的 Zariski 闭包的单位分支按 Betti 标记下降到有理群 \(D\)。任意 \(k\) 系数多项式在 \(c^{-1}\) 上为零，就在 \(D(\mathbb C)c^{-1}\) 上为零。乘行列式的幂后也适用于正规函数。对 \(c\) 用右轨道。
* [Z] OpenAI，[Algebraic independence of odd zeta values，§3](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L459-L875)、[§4 的整系数论证](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L929-L1058)和[附录](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L1239-L1475)。采用其相容实现与有限系数比较。原文的稠密性命题只对原系统陈述，下文核实更换系统的步骤。
* [DG] Deligne–Goncharov，[Groupes fondamentaux motiviques de Tate mixte](https://arxiv.org/pdf/math/0302267)，§§1–4 对混合 Tate 范畴、Kummer 类和路径的构造。四次分圆字基用 [Deligne §6](https://www.numdam.org/article/PMIHES_2010__112__101_0.pdf#page=30) 和 [Brown §4 第17页](https://arxiv.org/pdf/1407.5165#page=17) 的动机形式，不预设 Deligne 的数值猜想 5.6。
* [LL] Long–Le Blanc，[A relative Schanuel theorem over fields of periods，§9](https://hexagonmath.org/pdf/2612.01535v1#page=23)。命题 9.1 给出 Γ 权表，定理 9.2 包括奇 ζ 和素数对数。这里沿用权记法，下界采用超椭圆曲线和经典 CM 理论。β 侧已有 [Jack Ryan 的条件性预印本](https://github.com/jackryan225/broadhurst-deligne-periods/tree/0f195538ceb45a68e566f08d4930be872397d34c) 与 [Dugongue 的条件性文稿](https://github.com/Dugongue/MathProofs/blob/26084a4328270fcbdd93b76298d0399bbb9c437f/DecemberTheoremsAndApplications/Cyclotomic.md)。

[O] 与 [Z] 固定到 0a7d702ba75db81ba09de7600adeefcd637588c1。[官方 Lean 范围说明](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/382.md)未将一般周期轨道定理列入 Comparator 目标。本文第 3–6 节使用书面输入，最后再核对仓库内的另一条路线。

### 先固定混合周期，再移动 Γ

设 \(V\) 为含 Tate 线的有限相容混合 Tate 系统，记 \(K_V=k(c_V)\)。取 \(C_N:y^2=1-x^N\) 的光滑完备模型。由[Γ 侧复核 §2–3](period_join_cm_audit_round302.md)，完整周期矩阵可取为
\[
 P_{ja}=\rho^{ja}(\rho^a-1)\frac2N\,\mathrm B(a/N,1/2),
\]
其中 \(\rho=e^{2\pi i/N}\)，\(1\le a<N\)，删去 \(a=N/2\)，\(0\le j<2g\)，\(g=\lfloor(N-1)/2\rfloor\)。包含第二类微分，旋转闭链给出可逆的范德蒙德矩阵。条目落在 \(K_V(\Gamma(a/N):1\le a<N)\) 中。其连通 CM 算术群是环面 \(T\)，Tate 乘子 \(\nu:T\to\mathbb G_m\) 的核有维数 \(\varphi(N)/2\)。复核文件逐个本原导子计算该维数。

**固定核引理。** 对 \(V\oplus H^1(C_N)\) 取联合连通算术群 \(D\)。它满射到 \(T\)，因为代数群像闭，满射在单位分支上仍满射。对 \(t\in\ker\nu(\mathbb C)\) 取提升 \((h,t)\)。两边共享 Tate 作用，故 \(h\) 在权分次上恒等而为幺幂元，\(t\) 为半单元。闭代数群包含元素的乘法 Jordan 分量，因此
\[
 \{1\}\times\ker\nu\subset D.
 \tag{2}
\]
把 \(P\) 的任意 \(K_V\) 系数关系中的分母清掉，应用 [O] 再限制到 (2)。系数值原样保留，故关系在整个 \((\ker\nu)P\) 上成立。由于 \(P\) 可逆，轨道维数为 \(\varphi(N)/2\)。这给出相对于 \(K_V\) 的下界，无需先计算 \(K_V\) 本身的超越次数。

当 \(N=p\) 为奇素数时，反射公式把 Γ 域缩至半组。数目与以上下界相同，故半组在 \(K_V\) 上独立。取 [Z] 的有限 ζ 系统即得第一个方向。要加入 β，下面另取同时容纳两族的 \(V\)。


## 3. 四次分圆系统的相容呈示

取 \(F=\mathbb Q(i)\) 的正虚嵌入，\(Y=\mathbb P^1-\{0,1,\infty\}\)。令 \(M_m\) 为 \(Y\) 上从 \(+1_0\)（正单位切点）到**普通点** \(i\) 的幺幂路径挠子的函数代数截到长度 \(m\)。这里 \(i\) 没有被从 \(Y\) 删去。取
\[
 V_m=M_m\oplus\mathbb Q(1)\oplus\mathbb Q(-1).
\]
按 [DG] 与 Brown 定理 4.1，\(M_m\) 属于 \(\mathrm{MT}(\mathbb Z[i,1/2])\)。只需要它是此满子范畴的对象，不要求一个固定截断生成整个范畴。

以下核查 [Z] 的普通有理终点变为 \(F\)-有理终点的步骤。对普通点 \(o\ne r\) 考虑 \(Y^j\) 及边界 \(D_j\)，边界方程是序列 \(o,t_1,\ldots,t_j,r\) 的相邻差。路径函数的三个实现取 [Z] 命题 3.2 的相对上同调。其交面图由重复坐标和插入常数给出，对 \(F\)-有理常数同样在 \(F\) 上定义。全交为空，删去若干等式后仍为同一自由坐标图。归一化 bar 复形与相对复形的比较只用这些面、退化和符号，故对 \(r=i\) 仍然适用。这里确实要用 [Z] 引理 3.1 的整张图的相容实现，而不仅是权分次。

边界通常不光滑。按 [Z] 引理 3.3，对每个差 \(f_a\) 增加 \(u_av_a=f_a\)。任一交集上的差分有独立微分，因为每条连通链至多有一个固定端。得到光滑仿射簇，取各收缩映射 \( (u_a,v_a)\mapsto(1,f_a)\) 的互补投影乘积，得到 \(H^j(Y^j,D_j)(-j-1)\) 对应的直和因子。所有映射仍在 \(F\) 上，有理 Betti、代数 de Rham、二进实现保持相容。这里使用 Tate 扭转消去移位。

切点按 [DG] §4 与 [Z] §3 处理。取普通点 \(x=1/2,z=-1\)，从 \(x\) 到 \(i\) 与从 \(x\) 到切点的路径，通过合成和逆给出所需路径。后一条路径模局部惯性由运回的生成元确定，缺失的绕行信息由比值 \(1/x=2\) 的 Kummer 路径恢复。\(x\) 处的环路用两条从 \(x\) 到 \(z\) 的路径作差。先在完成的幺幂群上作此构造，再取有限维子商，不能直接在有限阶截断中假设生成元的中心化子只有一维。各操作是动机映射。对偶由外幂和 Tate 行列式给出。故 \(V_m\) 具有 [O] 要求的呈示。辅助对象只用于呈示，不放进待算稠密性的群。

## 4. 算术像与动机周期的取值

令 \(\mathcal C\) 为 \(V_m\) 生成的满张量子范畴。也允许同时加入有限组奇素数 \(r\) 的 Kummer 动机 \([\mathbb Z\xrightarrow{1\mapsto r}\mathbb G_m]\)，此时在 \(F\) 的混合 Tate 范畴内取满子范畴，记扩大后的对象为 \(V\)。这些动机可由 \(\mathbb G_m\) 上端点 \(1,r\) 的普通路径呈示。

写 \(H=\operatorname{Aut}^\otimes(\omega_B|_{\mathcal C})=U\rtimes\mathbb G_m\)。作用在权分次的商为满的 Tate 环面，核 \(U\) 幺幂。因而 \(H\) 连通。选 Levi 截面后，\(U^{\rm ab}\) 的对偶由正权的扩张检测，即
\[
 \operatorname{Ext}^1_\mathcal C(\mathbb Q(0),\mathbb Q(n))
 \simeq\operatorname{Hom}_{\mathbb G_m}(U^{\rm ab},\mathbb Q(n)),\quad n>0.
\]
选环面不变提升 \(e\) 后取 \(u(e)-e\)，反之由加性映射构造三角表示即可。满性保证子范畴的扩张向 \(\mathrm{MT}(F)\) 的扩张群单射。

**二进检测需要在扩标量后成立。**

1. \(n\ge2\)。[Z] 引理 4.1 原陈述针对原文的 \(\mathcal C_N\)。其证明在 \(F=\mathbb Q(i)\) 上对任意 \(n\ge2\) 得到 \(B_n=H^1_{\rm mot}(F,\mathbb Z(n))\) 有限生成，以及 \(B_n/2^a\hookrightarrow H^1(F,\mathbb Z/2^a(n))\)。有限生成部分用该域无实位、系数比较、Bloch–Lichtenbaum 谱序列和 \(K_{2n-1}(F)\) 的有限生成。此处一开始就在 \(F\) 上，不需要从 \(\mathbb Q\) 限制。将有限组独立扩张清分母成 \(B_n\) 的元素。由 [Z] 引理 3.1 其整余循环与每个模 \(2^a\) 的类兼容。若一个二进线性组合是余边界，乘二的幂使系数和余边界原像整，逐个模 \(2^a\) 后在 \(B_n/2^a\) 得相同关系。取逆极限，有限生成保证得到 \(B_n\otimes\mathbb Z_2\) 中的关系。再张量 \(\mathbb Q_2\) 即迫使所有系数为零。此处没有把基域为 \(\mathbb Q\) 的奇权限制带入。
2. \(n=1\)。\(F^\times\) 本身不有限生成。由 [DG] 的 Kummer 描述，清分母后的有限组 \(x_j\in F^\times\) 对应权一扩张。若二进组合是余边界，同样清整并逐个模 \(2^a\)，有 \(\prod x_j^{b_j\bmod 2^a}\in F^{\times 2^a}\)。在各有限素理想取赋值，得到 \(\sum b_jv_{\mathfrak p}(x_j)=0\) 于 \(\mathbb Z_2\)。高斯整数单位群有限，故有理独立类的有限支撑赋值矩阵有非零满列子式，扩标量后仍独立。这也涵盖 \(1+i\) 和外加奇素数。

在 \(\mathbb Q_2\) 上令 \(D\) 为算术像的 Zariski 闭包。分圆特征像无限，故满投影到 \(\mathbb G_m\)。若 \(D\cap U\) 不能映满 \(U^{\rm ab}\)，其像为环面稳定的真子空间，某个正权上有非零等变泛函消灭此像。它对应的扩张限制到 \(D\) 后通过环面而分裂，违反上述检测。由幂零 Lie 代数的交换化上一组生成元的任意提升生成全 Lie 代数，得 \(D\supset U\)，因而 \(D=H_{\mathbb Q_2}\)。有限扩域仍稠密。

由 [O]，在实际比较矩阵处取值使比较挠子 \(T_V\) 的坐标环 \(k[T_V]\) 单射到 \(\mathbb C\)。理由是挠子有复点，任一在该点为零的正规函数清分母后在全轨道上为零，而全轨道正是整个挠子。这一步排除专门化产生的新关系。


## 5. 指定坐标及新加入的对数

先取 \(V_m\)，其比较挠子的函数拉回到大范畴，得到 Brown 记法中的动机周期。标准分次纤维函子与 de Rham 在 \(F\) 上识别，Betti 用正虚嵌入。Brown §4 的动机独立性在 \(\mathbb Q\) 向 \(k\) 的平坦基变换后仍成立。若有限挠子的函数有关系，拉回必然仍有关系。因而可在有限挠子上使用那组独立函数。

取 \(A=dt/(1-t), B_0=dt/t\)，字按积分先后书写。每个以 \(A\) 开头的字有唯一分块 \(AB_0^{n_1-1}\cdots AB_0^{n_s-1}\)。四次分圆的动机线性基包含所有这些字或空字乘任意非负次的 Tate 周期 \(L\)。在 shuffle 展开中，按 \(A<B_0\) 排序，若干单块之积的最大字是将块按长度降序逐一连接。因为能取 \(B_0\) 时提前取 \(A\) 会使字严格变小，第一块必须取最长者。归纳得不同单项式有不同首项，相同长度块只给非零的阶乘系数。可在完整动机环中展开，不要求总字长也不超过 \(m\)。因此 \(L,D_1,\ldots,D_m\) 在取值前代数无关，其中 \(D_n\) 是单块函数。第 4 节的单射将结论传到数值。

在所选路径上 \(L=2\pi i\)，\(D_n=\mathrm{Li}_n(i)\)。首个微分在原点正则，所以切点到径向路径的短转弧不改变这些积分。按级数的偶项与奇项拆分，
\[
 D_1=-\tfrac12\log2+\tfrac{\pi i}{4},\qquad
 D_n=-2^{-n}(1-2^{1-n})\zeta(n)+i\beta(n)\quad(n\ge2).
 \tag{3}
\]
[伯努利傅里叶公式](https://dlmf.nist.gov/24.8) 给 \(\zeta(2s)\in\mathbb Q\pi^{2s}\) 与 \(\beta(2s+1)\in\mathbb Q\pi^{2s+1}\)。保留 \(\pi\) 后，(3) 每行只引入一个新数，系数非零，是 \(k\) 上的可逆三角换元。尤其 \(D_2=-\pi^2/48+iG\)。这里没有用任意代数关系对复共轭保持不变之类的推断。完整的字序、收敛性见[分圆复核](period_join_beta_audit_round302.md)。

**加入其余素数对数。** 将 \(V_m\) 与 \(R'=R\setminus\{2\}\) 的 Kummer 系统直和为 \(V\)。扩大后动机群在原群和各 Kummer 群上的投影满，单独满投影不足以证明各对数独立。取共同 Tate 乘子的核，它是 \(U_m\times\mathbb G_a^{R'}\) 的闭子群，\(U_m\) 为 \(V_m\) 对应的幺幂群。若其在交换化上的像不满，则如第 4 节得到一个非零线性组合，其扩张在扩大后的范畴中分裂。除权一外没有新增方向，而原子范畴的权一类落在
\(\mathbb Z[i,1/2]^\times\otimes\mathbb Q=\mathbb Q\cdot[1+i]\)
（右端表示乘法类的一维线性张成）。各奇素数的类由其上方素理想的赋值逐一检测，和旧方向无交，故这种分裂不可能。再用幂零 Lie 代数论证，得到完整直积核。固定 \(V_m\) 后，按 Betti 环路的归一化，各对数坐标可独立变成 \(\log r+2\pi i\,t_r\)，其中 \(t_r\) 是任意复数。因此它们在 \(k(c_{V_m})\) 上独立。任取 \(m\ge\max(\{1\}\cup J\cup B)\)，再取子族即得
\[
 K\subset K_V,\qquad \operatorname{trdeg}_k K=1+|R|+|J|+|B|.
\]

## 6. 任意 Γ 子集的秩与合并

在 \(K_V\) 上使用第 2 节的相对下界。由[Γ 复核 §5–6](period_join_cm_audit_round302.md) 的分布关系，生成元 \(e_x\) 模反射、乘法构成的有理向量空间 \(E_N\) 至多有 \(\varphi(N)/2\) 维。每条形式关系清分母后给出 Γ 值的 Laurent 单项式代数于 \(k(\pi)\) 的关系。因此全分母的相对上界恰与下界相等，每个符号基必须映成在 \(K_V\) 上独立的一组数。

这里补足从形式秩到式 (1) 的可计算矩阵的等同。赋值 \(e_x\mapsto c_x=(\{ux\}-1/2)_u\) 保持反射。对 \(\ell d\mid N,\ x=a/d\) 最简，乘 \(u\) 置换全部 \(\ell\) 个原像，故
\[
 \sum_{j=0}^{\ell-1} c_{(x+j)/\ell}=c_x .
\]
像包含每个奇特征分量。确实，取其本原导子 \(f\mid N\) 和本原特征 \(\psi\)，列 \(c_{1/f}\) 在该特征上的投影是否为零由
\(\sum_{a\in U_f} a\overline{\psi(a)}/f=-L(0,\bar\psi)\)
决定。由本原奇特征函数方程和 \(L(1,\psi)\ne0\) 它非零；参见 [LL, §9.2] 与 [Dirichlet 特殊值公式](https://people.math.harvard.edu/~elkies/M229.22/l1x.pdf#page=2)。列族对单位作用稳定。故像是全部奇函数，维数 \(\varphi(N)/2\)，该映射为同构。所用系数是有理数，复角色只用来计算秩。

从 \(X\) 的列中选极大无关集，可扩为全体列的基。这给相对于 \(K_V\) 的下界，缩小系数域至 \(K\) 仍然成立。反向上界使用的乘法与反射只需 \(k(\pi)\subset K\)，在小域内也成立，故式 (1) 得证。特别地，已知两组分别独立不能代替 (2) 或此处的相对下界。

对素数分母 \(p>2\)，各列平移检测全部奇特征，反射只需半组。不同奇素数与分母 4 的非零分量具有互异导子，在任意公倍数上仍相互独立。更一般地，每个素数任选至多一个幂 \(q>2\)，其互素半组同样全独立，证明见 Γ 复核 §6。对照 \(N=14\)，有 \(c_{1/14}=c_{3/14}+c_{5/14}\)，三列秩为二。倍增与反射给出
\[
 \pi^{1/2}\Gamma(1/14)
 =4\sin(3\pi/14)\sin(5\pi/14)\Gamma(3/14)\Gamma(5/14).
\]
所以合数分母互素半组的直接推广会失败。此处仅给出相对超越次数，不主张未经饱和的整关系生成理想。


### 6.1 哪些合数分母也能取完整互素半组

把 Γ 侧复核 §6 的角色判据化成仅含模幂的检验。记
\[
 X_N=\{a/N:1\le a<N/2,\ (a,N)=1\},\qquad
 M_\ell=N/\ell^{v_\ell(N)}\quad(\ell\mid N\text{ 为素数}).
\]
则有纯有理矩阵结论
\[
 \operatorname{rank} C_{X_N}=\varphi(N)/2
 \quad\Longleftrightarrow\quad
 \forall\ell\mid N\text{ 为素数},\quad
 -1\in\langle\ell\rangle\pmod{M_\ell}.
 \tag{4}
\]
这里允许指数为零。模 1 和模 2 的条件恒真。按 (1)，这正是把全部互素半组同时加到 \(K\) 上仍独立的条件。

事实上，丢失方向当且仅当存在某个奇特征，其导子不含某个 \(\ell\mid N\)，且本原特征在 \(\ell\) 处取 1。固定这个 \(\ell\)，候选特征恰为 \(U_{M_\ell}/\langle\ell\rangle\) 的奇特征，沿约化满射拉回。有限阿贝尔群的特征分离元素，故此商存在奇特征当且仅当 \(-1\) 在商内非平凡。若存在，恰有半数特征为奇。由此得 (4)，也能用容斥算出精确秩。对素因子集 \(P\) 的子集 \(S\)，记
\[
 M_S=N/\prod_{\ell\in S}\ell^{v_\ell(N)},\qquad
 H_S=\langle\ell\bmod M_S:\ell\in S\rangle\subset U_{M_S}.
\]
在模 1 时取平凡群。要求所有 \(\ell\in S\) 同时导致缺失的特征就是 \(U_{M_S}/H_S\) 的奇特征。因此
\[
 \operatorname{rank} C_{X_N}
 =\sum_{\substack{S\subseteq P\\ -1\notin H_S}}
 (-1)^{|S|}\frac{\varphi(M_S)}{2|H_S|}.
 \tag{5}
\]

例如 \(N=2p\) 且 \(p\) 是奇素数。令 \(d=\operatorname{ord}_p(2)\)。模 \(p\) 的单位群中唯一的二阶元为 \(-1\)，所以 \(d\) 偶时满秩，\(d\) 奇时恰少 \((p-1)/(2d)\) 维。取 \(p=7\) 即上例，取 \(p=31\) 则 15 个数只增加 12 维。由二次互反律的第二补充律，所有 \(p\equiv7\bmod8\) 均有 \(d\mid(p-1)/2\) 为奇数，而 \(p\equiv3,5\bmod8\) 时 \(d\) 必为偶数。故失败情况不限于单一小分母。

### 6.2 去掉 π 后会怎样

为避免把依赖于 \(\pi\) 的关系误当成 Γ 值自身的关系，按 [LL, 命题 9.1] 将常数分量分出，取列
\[
 w_\pi=(2,0),\qquad w_x=(1,c_x).
\]
这里零表示整列零向量。允许从这些列中任意选取，所选数在 \(k\) 上的超越次数恰为对应列秩。再加入第 1 节的对数、奇 ζ、偶 β，各增加一维。

证明时令 \(g_x=\Gamma(x)/\sqrt{\pi}\)，取正根。反射和乘法在这个归一化下都只有代数因子，分别为 \(1/\sin(\pi x)\) 和 \(2^{(\ell-1)/2}\ell^{1/2-x}\)。所以若 \(\sum a_xc_x=0\)，其中 \(a_x\) 为整数，则 \(\prod g_x^{a_x}\in k^\times\)。具体做法是把有理关系表示成第 6 节的反射与分布关系，清分母后再取代数数的正根。于是增广列的任一整数关系给出所选数的 Laurent 单项式等于代数数。

即使所选数不含 \(\pi\)，也先把所选列的一组基扩为 \(\{w_\pi\}\cup\{w_x:x\in X\}\) 的列基。每个非基列清分母后给出相应数的正整数次幂等于基值的 Laurent 单项式乘代数数。由 (1) 补入 \(\pi\) 的完整列表在固定对数、奇 ζ、偶 β 后的超越次数就是完整列秩 \(1+\operatorname{rank} C_X\)，故该基对应的数在相同系数域上联合独立。再限制到原列表，得子表秩公式。

进一步，任意 \(k\) 系数多项式关系可逐项检验。先按对数、奇 ζ、偶 β 各自的指数和 π、Γ 部分的总权向量分组。每组取代表单项式，其余项除以它是可由上段计算的代数数。各组分别相消是充分必要条件。为证必要性，在增广列生成的自由阿贝尔群中取一组整基，取其在原指数格中的提升。相应 Laurent 单项式生成的域已含原数，因为每个权差为零的比值都在 \(k^\times\)。由秩公式这些基单项式与额外变量联合独立。不同组给出不同 Laurent 单项式，故不能互消。这里用到全部整数核，不假定原始反射和乘法生成元已是饱和格。

特别地，分母 14 的三个 Γ 值**单独**取时增广列秩为三。上面的明确关系含 \(\sqrt\pi\)，只在预先固定 \(\pi\) 时把相对自由度降至二。该区别也适用于一切含反射对的例子。

## 7. 上游还存在一条更强的核验路线

上文没有假设 Dirichlet 全族的数值独立性。另查 [OpenAI 的源码证明项](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Proofs/CommonPeriodFields.lean#L403-L416)，发现同一版库内的 DirichletOverOne.assembled。展开 [OverOne](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MixedTate/OverOne.lean#L13-L17)、[DirichletOver](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MixedTate/Dirichlet/Over.lean#L12-L14) 和 [DLIndex](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MixedTate/Dirichlet/Index.lean#L21-L55)，其第一项给出
\[
 \bigl(L(n,\chi):n\ge2,\ \chi\text{ 本原},\ \chi(-1)=(-1)^{n-1}\bigr)
 \quad\text{在 }F_1\text{ 上代数无关}.
\]
这里 \(F_1\) 是 [1-动机周期域](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MixedTate/OneField.lean#L17-L40)，不是所有混合 Tate 周期的域。第二项还允许在仅取非平凡特征时把全部普通多重 ζ 加入系数域。要区分库内证明与单独的 Comparator 检验。本轮没有重新编译这棵上游依赖树。

具体特化采用导子 1 的平凡特征和导子 4 的唯一非平凡特征。后者在偶数为零，在 \(2j+1\) 为 \((-1)^j\)，两种索引互不重复。若采用上述一般命题，偶 β 族与奇 ζ 族在 \(F_1\) 上自动独立。Kummer 周期给出 \(\pi,\log r\in F_1\)。

对任意 \(N\ge3\)，费马曲线 \(x^N+y^N=1\) 上正象限弧的积分
\(\int y^{j-N}dx=\mathrm B(1/N,j/N)/N\) 在 \(1\le j\le N-2\) 来自正则微分。分别旋转 \(x,y\) 并取两次差，使边界相消，周期只乘一个非零代数数。经曲线的 Jacobian 即属 \(F_1\)。最后 \(j=N-1\) 的 Beta 值由反射公式给出。连乘得
\[
 \Gamma(1/N)^N=\prod_{j=1}^{N-1}\mathrm B(1/N,j/N)\in F_1 .
\]
递推得所有 \(\Gamma(a/N)\) 均代数于 \(F_1\)，\(N=2\) 用 \(\Gamma(1/2)^2=\pi\)。这一步只需要代数性。代数无关性在代数扩张下保持。因此已在小域上证独立的 Γ 子表、\(\pi\) 及素数对数，可再加入任意多个不同的上述 Dirichlet 索引。取第二项则可把 Γ 和普通多重 ζ 同时放进系数域，再研究非平凡特征。

**第二项的独立推论。** 令 \(\mathcal Z\) 为[所有收敛的普通多重 ζ 值](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MixedTate/MZVField.lean#L14-L26)，令
\[
 E=k\big(\pi,\ \log r\ (r\text{ 为素数}),\quad
          \Gamma(x)\ (x\in\mathbb Q_{>0}),\ \mathcal Z\big).
\]
若采用上述非平凡特征的独立性及 \(F_1\) 的周期识别，则所有 \(\beta(2m)\ (m\ge1)\) 在 \(E\) 的相对代数闭包上仍联合代数无关。确实，递推移位覆盖全部正有理参数，每个生成元均代数于 \(F_1(\mathcal Z)\)，故 \(E\subset\overline{F_1(\mathcal Z)}\)。导子 4 的特征非平凡，遂可用第二项及代数扩标量。这里不需要知道普通多重 ζ 之间的全部关系，也不要求 Γ 值自身相互独立。本段结论用到比第 1 节式 (1) 更大的系数域，不能仅由 (1) 推得。

[本轮 Lean 文件](PeriodJoin302.lean)把一般独立性当作显式参数，专门处理全体偶 β 级数的无限族索引、奇 ζ 索引、代数扩标量和两族拼接。它不证明 [O]、[Z]、CM 周期秩或 \(F_1\) 的几何识别。以上两条推导共享公开输入，不构成上游定理的两次独立验证。
