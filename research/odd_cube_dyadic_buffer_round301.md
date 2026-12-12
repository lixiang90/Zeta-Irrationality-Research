# 第301轮 · 反设分母与稀疏高频正修正

按[任务书](odd_cube_dyadic_charter_round301.md)，固定奇数 \(s\ge3\)，仅反设
\(\zeta(s)=a/b\)，\((a,b)=1,\ b>0\)。写 \(b=2^\tau B\)，\(B\) 奇，
\(w=\omega(B)\) 为不同奇素因子数。设
\[
 \gamma=\begin{cases}0&w\le1,\\1-1/w&w\ge2.\end{cases}
\]
以下选择无界偶数 \(D\) 和 \(d=s-1,\ e=D\mathbf1,\ N=(D+1)^d,\ L=4^{dD}=2^\lambda\)。
在[第300轮反正弦格](odd_cube_sync_audit_round300.md)上，取空奇素数集。对
\[
 \lceil(d-1)\log_2 D\rceil\le h\le\lambda-\tau
\]
有一族保留原正测度、另加非负密度的 Hankel 修正，满足
\[
 H=L^2,\qquad t=h(N-1),\qquad g=L^N 2^t,\qquad u=L^N/2^t,
 \tag{1}
\]
\[
 \log \big(2^{-t} F(\zeta(s))\big)
   = h\log 2+\frac{\gamma}{2}N\log N+O_{s,b}(N).
 \tag{2}
\]
这里是**反设下的构造**，没有断言实际 \(\zeta(s)\) 的无条件频谱稀疏。取 \(h=o(D)\) 保持原实率。相对第300轮，全部系数的共同约分深度不变，净量的 \(N\log D\) 项由 \(d/2\) 降为 \(d\gamma/2\)。可令 \(h\) 比 \(\log D\) 增长得快，甚至与 \(D\) 同阶，但本构造实际清整后始终增长。

**第6节另给出一个条件性的负线性净率。** 反设奇部为素数且分子满足一个有限同余检验时，改变低频权可使 \(2^{-t}F(\zeta(s))\) 指数趋零。衰减常数仍小于清除反设奇分母所需的 \(\log p\)。

## 1. 由反设分母选择无界频谱

写 \(P_0=1,\ P_j(u)=2T_j((u-2)/2)\ (j>0)\)，\(\Phi_j(u)=\prod_iP_{j_i}(u_i)\)。下文 \(j\in\{0,\ldots,2D\}^d\)，不等号逐坐标理解。置 \(C_j=[u^e]\Phi_j(u)\)，则 \(C_j=0\) 除非 \(j\ge e\)。一元恒等式为
\[
 [u^D]P_{D+r}(u)=(-1)^r[z^r]\frac{1+z}{(1-z)^{2D+1}}\qquad(r\ge0).
 \tag{3}
\]
事实上 \(1+\sum_{j>0}P_j(u)z^j=(1-z^2)/((1+z)^2-uz)\)，取 \(u^D\) 系数即可。

当 \(B>1\)，写 \(B=\prod_{p\mid B}p^{v_p}\)。令实参数 \(R\to\infty\)，取 \(k_p=\lfloor\log_p R\rfloor\ge v_p\)，置
\[
 2D+1=c\prod_{p\mid B}p^{k_p},
 \qquad c\in\{1,3\}
\]
使右边为 \(1\bmod 4\)，故 \(D\) 是偶数且 \(D\asymp_b R^w\)。记 \(M_p=p^{k_p-v_p+1}\asymp_b D^{1/w}\)。由特征 \(p\) 下的 Frobenius 恒等式和 \(x\equiv y\bmod p^l\Rightarrow x^p\equiv y^p\bmod p^{l+1}\)（\(l\ge1\)），
\[
 (1-z)^{p^{k_p}}\equiv(1-z^{M_p})^{p^{v_p-1}}\pmod{p^{v_p}} .
\]
形式幂级数常数项为 1，可取相应幂次并求逆。由 (3)，若 \(p^{v_p}\nmid C_j\)，则每个 \(j_i-D\) 都等于 \(0\) 或 \(1\bmod M_p\)。于是
\[
 \mathcal E=\{j\ge e:B\nmid C_j\}
 \ \subset\
 \bigcup_{p\mid B}\ \bigcup_{\delta\in\{0,1\}^d}
 \{e+\delta+M_p l:0\le l_i\le \lfloor D/M_p\rfloor\}.
 \tag{4}
\]
右端只有 \(O_{s,b}(1)\) 个等差盒，每盒至多 \(O_{s,b}(N^\gamma)\) 个格点。若 \(B=1\)，任取无界偶数 \(D\)，此时 \(\mathcal E\) 为空。若 \(w=1\)，(4) 的格点数有界，常数可依赖于素数幂分母。

## 2. 只在高频取整，并保留全部系数的见证

令 \(q=2^h,\ \alpha=L a/b=q\,2^{\lambda-h-\tau}a/B\)。在变量 \(u_i=4y_i\) 下，规定实际 Chebyshev 矩为
\[
                  b_j=z_j+\alpha C_j,\qquad z_j\in\mathbb Z .
\]
用 \(u^k=\sum_j U_{kj}\Phi_j(u)\)，\(U_{kj}=\prod_i\binom{2k_i}{k_i-j_i}\) 反变换，得到
\[
  \int(4y)^k\,d\widetilde\mu=A_k+\alpha\mathbf1_{k=e},\qquad A=Uz
\]
（正测度在下节实现）。要求 \(z_0/q\) 为正奇数。对非零 \(j\not\ge e\) 取 \(z_j=0\)。在 \(j=e\) 令 \(z_e/q\) 为最靠近 \(-\alpha/q\) 的奇整数，在 \(j=2e\) 令 \(z_{2e}\) 为最靠近 \(-\alpha C_{2e}\) 的 \(1\bmod 2q\) 整数。故 \(|b_e|,|b_{2e}|\le q\)。其余 \(j\ge e\) 令 \(z_j/q\) 在 \(-\alpha C_j/q\) 的上下相邻整数中取值。若 \(j\notin\mathcal E\)，可直接使 \(b_j=0\)。仅 \(\mathcal E\cup\{e,2e\}\) 可有非零高频。

由于 \(h\ge1\)，\(A_{2e}\) 为奇数，其他 \(A_k\) 均为 \(q\) 的倍数。并且
\[
       A_0/q\equiv A_e/q\equiv1\pmod2,\qquad
       A_k/q\equiv0\pmod2\quad(k\ne0,\ k\not\ge e).
\]
这里用到 \(U_{k0}\) 在 \(k\ne0\) 时为偶数。允许 \(k>e\) 的非端点任意改变商的奇偶性。

置 \(F(X)=\det(A_{i+j}+LX\mathbf1_{i+j=e})_{0\le i,j\le e}\)。除第 \(e\) 行外每行均可在整系数环中除以 \(q\)。除后常数矩阵模 2 的第 \(e\) 行只剩第 \(e\) 列，删去该行列后第 0 行只剩第 0 列。再删去后按 \(j\mapsto e-j\) 反转列，内部矩阵非零项要求 \(i\ge j\)，对角全为 1。因此 \(v_2(F(0))=h(N-1)\)，全体系数共同赋值准确为 \(t\)。原变量中 \(Q=L^{-N}F\)，端点 \(A_{2e}\) 奇给出 \(H=L^2\)。首项 \(\pm L^N\) 排除奇素数内容，证明 (1)。

## 3. 等差盒上的符号平衡与原测度

记 \(\nu\) 为反正弦乘积概率测度，\(y_i=(1+\cos\theta_i)/2\)，\(f_j(\theta)=\prod_i\cos(j_i\theta_i)\)。由正交性
\(\int \Phi_i(4y) f_j\,d\nu=\mathbf1_{i=j}\)。可取上述相邻整数，使
\[
       W=\sum_{j\ne0} b_j f_j,\qquad
       \|W\|_\infty\le C_{s,b}qN^{\gamma/2}.                         \tag{5}
\]
证明如下。两个指定端点只耗 \(2q\)。将其余例外格点不重复分配到 (4) 的盒，单盒内写 \(j=e+\delta+M_p l,\ 0\le l_i\le K=\lfloor D/M_p\rfloor\)。对每个坐标展开
\[
 \cos(j_i\theta_i)=
 \cos((D+\delta_i)\theta_i)\cos(l_i M_p\theta_i)
 -\sin((D+\delta_i)\theta_i)\sin(l_i M_p\theta_i).
\]
故只须对同一组取整误差 \(b_j/q\)，同时控制 \(2^d\) 个频率为 \(l\) 的正余弦乘积和。补齐未用列为零列。在整周期上按每轴 \(O_s(K+1)\) 个等距点取网格，以这 \(2^d\) 组网格值为矩阵行，列数 \(J'=(K+1)^d\)，行数介于 \(J'\) 与 \(O_s(J')\)，矩阵元绝对值至多 1。应用[第300轮第五节](odd_cube_sync_audit_round300.md)的部分着色与逐位取整，网格误差为 \(O_s(\sqrt{J'})\)。同节的三角多项式导数界适用于正弦和余弦，取每轴 \(256d(K+1)\) 点即可将连续上界控制在网格上界的两倍。\(K=0\) 直接取整即可。提出的平移因子绝对值至多 1，合计有限个盒即得 (5)。因此这里无需在大频率 \(D\) 的全网格上额外支付 \(\sqrt{\log D}\)。

需要加在原 \(\mu\) 上的修正也可取非负。由[原权 U4](odd_cube_projection_round292.md)，积分掉锚 \(y_s^D\) 后 \(\mu([0,1]^d)=O_s(1/D)\)。令
\[
 W_\mu=\sum_{0\le j\le2e}\left(\int\Phi_j(4y)\,d\mu\right) f_j,
 \qquad \|W_\mu\|_\infty=O_s(D^{d-1})
\]
（\(|\Phi_j|\le2^d\)）。取正奇数 \(z_0/q\asymp_{s,b}N^{\gamma/2}\)，使 \(z_0\ge2(\|W\|_\infty+\|W_\mu\|_\infty)\)。这用了 \(q\ge D^{d-1}\)。令
\[
       d\widetilde\mu=d\mu+(z_0+W-W_\mu)\,d\nu .
\]
新增密度非负。实际测度在全部所需矩上恰等于 \((z_0+W)d\nu\)，总低频除常数项外全部消失。此处只扣去有限阶投影，无需用常数倍 \(\nu\) 逐点支配零端可能无界的原密度。且 \(\alpha=L\zeta(s)\) 在原矩与指定矩中完全抵消，新增矩的有理性可直接由 \(z_j\) 和原有理部分验证。

## 4. 实际费用与边界

令 \(n=D+1\)。因张量首一基 \(\Phi_i\) 在 \(\nu\) 下的平方范数为 \(2^{\#\{a:i_a>0\}}\)，有
\[
  (z_0/2)^N\,2^{dD n^{d-1}}\ \le F(\zeta(s))
     \le (3z_0/2)^N\,2^{dD n^{d-1}}.
\]
代入 (1) 即得 (2)，且下界在取 \(z_0\ge 3q\) 时已严格增长。实际上 \(B^N2^{-t}F(a/b)\) 已为整数，因每个 \(LX\) 在代入后清 \(B\) 即可被 \(q\) 整除。上述正增长在使用这个较小的分母时仍然存在。

对于其他正测度，若也使非零低频 \(j\not\ge e\) 全部消失，则有一个无关密度形状的检验。将各 \(\theta_i\) 独立随机取正负号，提升为环面正测度，质量为 \(z_0\)。频率 \(j\in\{D,\ldots,2D-1\}^d\) 的指数函数两两正交，因为差频率的绝对值逐坐标小于 \(D\)。以常数函数作 Bessel 投影，得
\[
      z_0^2\ge4^{-d}\sum_{D\le j_i<2D}|b_j|^2
      \ge 4^{-d}q^2\sum_{D\le j_i<2D}
                \left\|\frac{\alpha C_j}{q}\right\|_{\mathbb R/\mathbb Z}^2 .
\]
第二步使用这些位置 \(q\mid z_j\)。这也适用于边界原子和离散谱。它限制总质量，未给出任意正修正的行列式下界。本文未排除允许低频、改变模二秩或利用高频使大量特征值变小的其他代表。

## 5. 奇部为素数时，离散谱可达到最低质量

若 \(B=p\) 是奇素数，取 \(2D+1=p^{2k}\)，\(k\to\infty\)，并令
\((d-1)\log_2D+C_{s,p}\le h\le\lambda-\tau-1\)，其中常数取得充分大。这时可把上面的总质量降至 \(z_0=q\)，已是 \(q\mid A_0\) 时最低的正质量。仍有 (1)，而且有准确的一阶余量
\[
 \log(2^{-t}F(\zeta(s)))=h\log 2+N c_d(\beta)+o_{s,p}(N),
 \quad
 c_d(\beta)=d\log 2-\sum_{l\ge1}\frac{\beta^{2l}}{2l}
        \left(\frac{\binom{2l}l}{4^l}\right)^d
 \ \ge\ d\log 2-\tfrac12>0.                                     \tag{6}
\]
以下给出可随 \(D\) 改变的 \(\beta\) 和误差证明。

由 (3) 模 \(p\) 可知 \(C_{e+\delta}\equiv(-1)^{|\delta|}\) 对全部 \(\delta\in\{0,1\}^d\) 成立，其余 \(C_j\equiv0\)。取 \(\beta\) 为 \(\alpha/q\) 加上一个奇整数后绝对值最小的数，于是 \(1/p\le|\beta|\le1-1/p\)。指定
\[
 b_0=q,\qquad b_{e+\delta}=q\beta(-1)^{|\delta|},\qquad
 b_{2e}=1,
\]
其余全零。由于 \(\alpha/q\) 的既约分母为 \(p\)，\(z_j=b_j-\alpha C_j\) 满足第2节所需全部整性和同余。这里不要求非中心高频选取最近代表。

每轴取 \(2D+1\) 次方为 \(-1\) 的单位根的均匀角，乘积测度在 \(y\) 上的像记为 \(\sigma\)。直至每轴 \(2D\) 次，它与 \(\nu\) 有相同的矩。对 \(0\le j\le 2D\)，一轴均值满足
\[
 \mathbb E_\sigma P_j(4y)\cos(D\theta)
     =\mathbf1_{j=D}-\mathbf1_{j=D+1}.
\]
这是因非零频率中只有 \(2D+1\) 在乘积展开后可能成为该阶的倍数，其余弦均值为 \(-1\)。所需测度可取
\[
 d\widetilde\mu=d\mu+
     q(|\beta|+\beta f_e)\,d\sigma+
     (q(1-|\beta|)+f_{2e}-W_\mu)\,d\nu .
\]
离散修正非负，连续修正因 \(q/p\ge 1+\|W_\mu\|_\infty\) 也非负。全体实际矩恰如指定。因 \(\sigma\) 和 \(\nu\) 在所用次数内矩相同，且 \(|f_e|,|f_{2e}|\le1\)，在 \(\Phi_i\) 基下除以 \(q\) 的 Gram 矩阵特征值一致位于常数区间 \([1/(2p),4\cdot 2^d]\)。

在内部指标 \(\{1,\ldots,D-1\}^d\) 上，由余弦乘积公式，该归一化矩阵恰为
\[
      2^d I+\beta R^{\otimes d},\qquad
      R_{ij}=\mathbf1_{i+j=D}-\mathbf1_{i+j=D+1}
      \quad (1\le i,j\le D-1).
\]
其余边界指标只有 \(O_s(N/D)\) 个，Schur 补的谱也在上述区间，故对数误差 \(O_{s,p}(N/D)\)。令 \(S\) 为单步下移阵，\(J'\) 为反转阵，则 \(R=(I-S)J'\)，\(\|R\|\le 2\)，\(R^2=(I-S)(I-S)^\mathsf T\)。对固定 \(l\)，除 \(O(l)\) 个边界位置以外，\(R^{2l}\) 的对角元为 \((2-z-z^{-1})^l\) 的常数项 \(\binom{2l}l\)。\(R^{2l+1}\) 仅反对角附近带宽 \(O(l+1)\) 的元素可能非零，因而归一化迹趋零。将 \(\log(I+\beta 2^{-d} R^{\otimes d})\) 作幂级数展开再取迹，用 \(|\beta|\le1-1/p\) 统一控制尾和，即得 (6)。最后，归纳可证 \(\binom{2l}l/4^l\le(l+1)^{-1/2}\)，且 \(d\ge2\)，故级数至多 \(\sum_{l\ge1}1/(2l(l+1))=1/2\)。这给出了最低质量实现的实际行列式，无需从质量下界猜测行列式大小。

## 6. 改变低频权后，部分反设可得到严格负线性净率

本节仍取 \(B=p\) 为奇素数。增加一项有限的假设检验，要求存在整数 \(m_0\ge0\) 和偶整数 \(c\) 使
\[
            c\equiv 2^{m_0} a\pmod p,\qquad 0<|c|<p/2^d .           \tag{7}
\]
例如 \(a\equiv1\bmod p,\ p>2^{d+1}\) 时可取 \(c=2\)。取 \(2D+5=p^{2k}\)，故 \(D\) 为偶数。令 \(h=o(D)\) 且 \(h\ge 6d\log_2D\)，使
\[
   m=\lambda-\tau-h\ge1,\qquad m\equiv m_0\pmod{\operatorname{ord}_p(2)} .
\]
在 \(\lceil 6d\log_2D\rceil\) 上加一个有界整数即可满足同余。记 \(\beta=c/p,\ q=2^h\)。下述 Hankel 正修正仍满足 (1)，并有
\[
 \boxed{\displaystyle
  \log(2^{-t}F(\zeta(s)))=h\log 2-N\kappa_d(\beta)+o(N),\qquad
  \kappa_d(\beta)=\sum_{l\ge1}\frac{\beta^{2l}}{2l}\binom{2l}l^d,
  \quad 0<\kappa_d(\beta)<\tfrac12 .}                              \tag{8}
\]

### 整矩和正测度

写 \(x=4y=2+2\cos\theta\)，取一轴低频权 \(w(x)=x^2/2\)，乘积 \(W_*(x)=\prod_i w(x_i)\)。取 \(M=D+2\)，各轴均匀取 \(2M+1\) 次方为 \(-1\) 的单位根的角，像测度仍记为 \(\sigma\)。在每轴次数不超过 \(2D+2\) 时，\(\sigma\) 和 \(\nu\) 的矩相同。令 \(f=\prod_i\cos(M\theta_i)\)，\(\eta=2^d\beta\)。先取正测度
\[
 d\rho=q W_*\big((1-|\eta|)\,d\nu+(|\eta|+\eta f)\,d\sigma\big).
\]
对首一整系数多项式
\[
 U_i(x)=\frac{P_{i+1}(x)-P_{i+1}(0)}x,\quad
 0\le i\le D,\qquad v_i=(-1)^{i+1},
\]
在 \(w\,d\nu\) 下 Gram 为 \(T=I+2vv^\mathsf T\)。在一轴 \(w\cos(M\theta)\,d\sigma\) 下 Gram 为 \(\tfrac12 R\)，其中
\[
 R_{ij}=\mathbf1_{i+j=D}-\mathbf1_{i+j=D+1}.
\]
确实 \(P_{i+1}(0)=2v_i\)，所有常数项与单频 \(i+1\le D+1\) 均和 \(\cos(M\theta)\) 正交。二频乘积只在 \(i+j+2=M,M+1\) 时出现贡献，符号相反。因此在 \(U_i\) 的张量积基下
\[
              G_\rho=q(T^{\otimes d}+\beta R^{\otimes d}).           \tag{9}
\]

为使最末矩为奇数并保留原测度，在每轴次数 \(\le2D\) 的多项式空间上取泛函
\(\Lambda(P)=[x^{2e}]P-\int P(4y)\,d\mu\)。令 \(Z\) 为它在 \(W_*\,d\nu\) 下的表示多项式，即 \(\int PZ W_*\,d\nu=\Lambda(P)\)。对 \(i\le2D\)，
\[
 |U_i(x)|=\left|\frac{2\cos((i+1)\theta)-2(-1)^{i+1}}{2+2\cos\theta}\right|
 \le(i+1)^2
\]
（用 \(|\sin(jt)|\le j|\sin t|\)）。扩展到 \(2D\) 的一轴 Gram 仍为 \(I+2vv^\mathsf T\)，最小特征值至少为 1。张量积基的点值向量长度 \(O_s(D^{5d/2})\)，故表示多项式满足保守界
\(\|Z\|_\infty=O_s(D^{5d/2}+D^{5d-1})\)，这里使用 \(\mu\) 的质量 \(O_s(1/D)\) 和首项泛函仅取末坐标。
于是
\[
     d\widetilde\mu=d\mu+d\rho+ ZW_*\,d\nu
\]
是原测度加非负修正，因为 \(q(1-|\eta|)\ge\|Z\|_\infty\)。其实际 Gram 在 (9) 上仅增加 \(E_{ee}\)，即最末对角元加 1。

### 共同约分的准确见证

在一轴上由 (3) 得
\[
 \sum_{r\ge0}[x^D]P_{D+r}(x)\,z^r
 =\frac{1-z}{(1+z)^{2D+1}}
 \equiv\frac{(1-z)(1+z)^4}{1+z^{p^{2k}}}\pmod p .
\]
更直接地，在 \(U_i\) 基上可验证
\[
                  [x^D] U_i U_j\equiv R_{ij}\pmod p .
\]
事实上左端为 \([x^{D+2}] P_{i+1}P_{j+1}\)，因常数交叉项次数至多 \(D+1\)。差频率项同样无贡献。对和频率以 \(D+2\) 替换上式的 \(D\)，生成式模 \(p\) 为 \((1-z)/(1+z^{p^{2k}})\)，在所需范围内只剩两项。取张量积，令 \(K\) 为目标 \(J\) 变到这个整单位三角基后的矩阵，故 \(K\equiv R^{\otimes d}\bmod p\)。

新有理部分在同一基下为
\[
  A'=q\left(T^{\otimes d}+
       \frac{cR^{\otimes d}-2^m aK}{p}\right)+E_{ee}.
\]
由 (7) 括号内为整数阵。又因 \(c\) 偶、\(m\ge1\) 且 \(p\) 奇，括号内模 2 为单位阵。换回单项式基后仍是整 Hankel 矩，最末矩为奇数，因单位下三角变换保持末端外积 \(E_{ee}\)。在 \(A'+LXK\) 中除去末行以外每行的 \(q\)，常数矩阵模 2 行列式为 1。于是 \(t=h(N-1)\)，而 \(H,g,u\) 与 (1) 相同。整个新增矩仍为有理数，因实际矩扣除的目标项恰与原测度的目标项相同。

### 实处费用

从 \(I+\beta R^{\otimes d}\) 到实际 Gram 除以 \(q\)，增加的是正半定阵 \(T^{\otimes d}-I+q^{-1}E_{ee}\)，秩为 \(O_s(N/D)\)，算子范数 \(O_s(D^d)\)。原阵最小特征值至少 \(1-2^d|\beta|>0\)，故增加的对数行列式只有 \(O_{s,p}(N\log D/D)\)。第5节的迹极限证明原样适用于本节的 \(R\)，维数从 \(D-1\) 换为 \(D+1\)。对 \(\log(I+\beta R^{\otimes d})\) 展开得 (8)，且上界 \(1/2\) 由第5节同一估计给出。

若消去反设分母，\(p^N 2^{-t}F(a/b)\) 是正整数。由于 \(2^{-t}F(X)\) 首项为二的幂乘符号，代入后的奇分母恰为 \(p^N\)，无法在奇素数处再省。这一整数的对数仍为 \(N(\log p-\kappa_d(\beta))+o(N)>0\)。因此 (8) 仅在反设分母费用之前取得严格改善。

## 7. 纯二幂分母的 Hankel 校准

若 \(B=1\)，还可让清整后实际值恰为 1。取 \(h=o(D),\ h\ge6d\log_2D,\ q=2^h\)。此处改变低频权且不添加末端外积，故另算 \(H\)。一轴取 \(w(x)=x/2\)，首一整系数正交归一基为
\[
 V_i(x)=\cos((i+1/2)\theta)/\cos(\theta/2),\qquad
 V_0=1,\quad V_1=x-3,\quad V_{i+1}=(x-2)V_i-V_{i-1}.
\]
因 \(x=4\cos^2(\theta/2)\)，正交性由余弦积分直接给出。另有 \(\|V_i\|_\infty\le 2i+1\)。在每轴 \(\le2D\) 次的空间上，仍用第6节的表示多项式方法，仅将泛函换为 \(-\int P(4y)\,d\mu\)。由点值向量范数 \(O_s(D^{3d/2})\) 和正交性得表示多项式上界 \(O_s(D^{3d-1})\)。故可在原测度上加非负修正，使全部所需矩恰等于 \(q\prod_i w(x_i)\,d\nu\) 的矩。

此时实际 Gram 在张量 \(V_i\) 基下为 \(qI\)，而 \(\alpha/q=2^{\lambda-\tau-h}a\) 为偶整数，故有理部分除以 \(q\) 后模 2 为单位阵，\(t=hN\)。实际矩为 \(q\prod_i\binom{2k_i+1}{k_i}\)，只在 \(k=e\) 减去 \(\alpha\) 即得 \(A_k\)。记 \(s_2(m)\) 为二进制位和。由 \(v_2(m!)=m-s_2(m)\) 得
\[
 v_2\binom{2k+1}{k}=s_2(k+1)-1.
\]
因 \(s_2(k+2)\le s_2(k+1)+1\)，\(2k-s_2(k+1)+1\) 严格递增。故除中心外最大分母在 \(k=2e\) 取得，中心分母至多 \(2^{2dD-h}\)，也严格小于该端点。于是
\[
 H=2^{4dD-h-d(s_2(2D+1)-1)},\quad
 u=L^N 2^{-hN},\quad g=H^N/u,\qquad uQ(a/b)=1 .
\]
这是特定反设下的等号实现，构造使用了 \(B=1\)，不产生任何无理性结论。
