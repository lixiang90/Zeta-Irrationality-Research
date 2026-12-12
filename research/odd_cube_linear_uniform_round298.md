# 任意奇权的局部可逆矩阵与线性次数界

固定奇数 \(s\ge3,\ d=s-1\)。下述构造在每个权上只用正积分和有理部分分式。记 \(D\) 为正偶数，\(N=(D+1)^d\)。可取整数 \(L_s\ge s\) 和常数 \(C_s\)，使
\[
 L_s/s\longrightarrow1,\qquad C_s/s\longrightarrow 2\qquad(s\to\infty).
\]
对每个固定的 \(s\)，可确定地给出在立方体上为正的整系数多项式 \(W_D=1+o(1)\)，各坐标次数至多 \(C_s D\)。对应的反序矩阵为 \(TI+C_D\)，原序行列式记为 \(Q_D\)，系数本原乘子为 \(u_D\)。有
\[
 \frac{\log Q_D(\zeta(s))}{DN}\to-d\log4,\quad
 \sum_{p\le L_s D}v_p(u_D)\log p=o(DN),\quad
 \limsup_D\frac{\log u_D}{DN}
 \le s(C_s+1-L_s)+d\big(L_s(C_s+2)-C_s-1\big)-dL_s/2-d/s .       \tag{1}
\]
最右边在上述选取下为 \((2+o(1))s^3\)。先让 \(D\) 趋于无穷，再比较不同权的上界。这里的三次增长是保证值，实际费率能否低于 \(d\log4\) 尚未解决。

## 单值投影

以下 \(L=L_s\) 表示最大伸缩，[U1–U6](odd_cube_projection_round292.md) 的公共端点次数取零。将伸缩集合换成 \(\mathcal A=\{1,\ldots,d,L\}\)，置
\[
 c_\ell=\ell^d/\prod_{j\in\mathcal A\setminus\{\ell\}}(\ell-j).
\]
负项仍平移 \(b_\ell=\ell\)，正项不动。由插值多项式首项，\(\sum c_\ell\ell^{r-s}=\mathbf1_{r=s}\) 对 \(1\le r\le s\) 成立。故每个单项式仅在指数全等时有系数 1 的目标值，其他部分全为有理数。U4 的正性证明照用，因正负两组的 \(\ell^{1-s}\) 加权和相消，且最大伸缩项为正。锚指数固定为 \(D\)。若 \(W_D-1\) 每个单项的每个自由坐标次数都大于 \(D\)，其修正不影响目标矩阵。一致 \(1\le W_D=1+o(1)\) 就能用 U5 夹出 (1) 的实处极限。

## 一个辅助素数同时检查所有位移

先取 \(L=\lceil7d/6\rceil\)。对待整化素数 \(D/K<p<LD\)，固定 \(K\)，设 \(x=D/p,\ r=\lfloor2x\rfloor,\ m_\ell=\lfloor\ell x\rfloor\)。按[线性响应式 (1)](odd_cube_linear_local_round298.md) 舍去取整端点，用 \(\delta_*\) 表示每个剩余类中逐坐标最大的实际位移，写该类全部位移为 \(\delta_*-p\eta\)。每个 \(\eta_i\in[0,r]\)，每个 \(\delta_{*,i}>D-p\)。取辅助素数 \(R\) 和正整数 \(T\) 满足
\[
 A=L(x+r+6),\qquad A<R<2A,\qquad
 T=\left\lceil(R-m_L)/L\right\rceil=\lceil R/L-x\rceil .
\]
由 [Bertrand 定理](https://math.stanford.edu/~ksound/Math155W10/Bertrand.pdf#page=1) 对 \(\lfloor A\rfloor\) 应用即可，取区间内最小素数。于是 \(r+6<T<5x+13\)，且
\[
 L(T-1+x)<R\le L(T+x)<R+L,\qquad d(T+x)<R.                     \tag{2}
\]
最后一式由 \(R(1-d/L)>6(L-d)\ge d\) 得到。

对同一个类，列号 \(\eta'\) 遍历与行号相同的实际集合。取
\[
 H_{\eta'}=y^{\delta_*}\prod_{i=1}^d
          y_i^{(T-3-\eta'_i)p}(1-y_i)^{3p}.
\]
每一坐标最低次数超过 \(D+3p\)，最高次数至多 \(D+Tp\le (6+13L)D\)。实范数至多 \(4^{-3dp}\)。由 Frobenius，模 \(p\) 的响应是下列有理矩阵的约化，且其他类无响应，
\[
 B_{\eta,\eta'}=h_m\left(\prod_i y_i^{T-3+\eta_i-\eta'_i}(1-y_i)^3\right),\quad
 h_m(y^v)=\sum_{\ell\in\mathcal A}c_\ell\,
 \operatorname{rat}\sum_{k>m_\ell}\frac1{k\prod_i(k+\ell v_i)} .
\]

**判别式。** \(R^d B\) 在 \(R\) 处整，按指标和递增、再按字典序排列，模 \(R\) 下三角，对角恒为 \(c_L/(LT)\ne0\)。

事实上，展开后的自由下标都在 \([1,T+r]\) 内，锚为零。由 \(R>L(x+r+6)\) 及 \(T<R/L-x+1\) 得 \(T+r<R\)。所有非零极点差都是 \(R\) 单位，因为各差为伸缩乘未伸缩的差，且 \(R>L\)。伸缩系数也都是单位。调和端点至多 \(L(x+T+r)<R+L(1+r)<2R\)。所以乘 \(R^d\) 后仅剩恰好 \(d\) 重的自由极点，要求所有 \(v_i\) 等于同一整数 \(v\)。由 (2)，若 \(v<T\) 则调和端点小于 \(R\)。故必须 \(v\ge T\)，这要求每个 \(\eta_i\ge\eta'_i\)。在对角仅有 \(v=T\)，该单项系数 \((-1)^{3d}=1\)，且只有 \(\ell=L\) 的端点达到 \(R\)。部分分式中 \(d\) 阶系数为 \(-1/(LT)\)，调和数前再有负号，故得到所称对角元。这证明有理矩阵满秩。辅助素数 \(R\) 用于证明有理行列式非零，实际整化用的是另一个素数 \(p\)。

## 从秩到同一整数权

固定 \(K,s\) 时，所有 \(m,r,T,\eta\) 集合均只取有限种值。因此对充分大的实际 \(p\)，各个响应在模 \(p\) 下可逆。在 \(2\le K\le\log D\) 中选使全部非端点检验通过的最大整数，得到 \(K(D)\to\infty\)。无可用 \(K\) 的有限前缀取 \(W_D=1\)。按递增素数逐个完成 [\(s\) 位线性提升](odd_cube_linear_local_round298.md)，每位标量为 \(t p^j\prod_{p'<p}(p')^s\)，积只取已处理素数，\(0\le t<p,\ 0\le j<s\)。由[素数定理](https://dlmf.nist.gov/27.12)与分部求和，对数高度至多 \((s+o(1))p\)。每个 \(p\) 只有 \((2D+1)^d\) 列，且 \(3d\log4>s\)，故修正总和非负并一致趋零。遗漏的 \(p\le D/K(D)\)、取整端点及高次幂由 U6 的有限调和端点界仅付 \(o(DN)\)。所有受控素数处逐项整。再用[全尾式 (4)](odd_cube_linear_tail_round298.md)，取 \(M=\lambda=L,\ C_s=6+13L\)，即得对全部奇权有效的第一组常数。

## 大权时缩短支撑

对充分大的 \(d\)，在 \(d+\lceil\sqrt d\rceil\le L\le\lceil7d/6\rceil\) 中取最小的整数，使每个 \(0\le x\le1/3\) 都存在素数
\[
                     d(2+x)<R\le L(2+x).                          \tag{3}
\]
这是有限区间覆盖检验，素数只须查到 \(7L/3\)。对任意固定 \(0<\epsilon<1/6\)，素数定理保证 \(L=\lceil(1+\epsilon)d\rceil\) 最终可行，因为每个充分大的 \(z\) 到 \((1+\epsilon)z\) 间都有素数。故 \(L/d\to1\)。

在 \(x\le1/3\) 时取 \(T=2\)，把列中的 3 换成 1。这里 \(r=0\)，每类只有一行，(3) 和 \(L(1+x)<d(2+x)\) 保证 (2)，同一对角计算仍成立。最小指数为 \(p-D>D\)，列范数至多 \(\exp[-pd E(2/3,1)]\)，其中 \(E(a,b)=(a+b)\log(a+b)-a\log a-b\log b\)，\(E(2/3,1)>1\)。故大权时足以支付 \(sp\)，最高次数至多 \((2L+1)D\)。

在 \(x>1/3\) 仍用原列和 \(T=\lceil R/L-x\rceil\)，只把 \(A\) 换成 \(L\max(x+r+6,d/(L-d))\)。这仍保证 (2)，且 \(T<5x+13+2\sqrt d\)。由 \(p<3D\)，最高次数至多 \((45+6\sqrt d)D\)。最终这小于 \((2L+1)D\)。只在 (3) 可行、\(d E(2/3,1)>s\) 且次数比较通过时用此加速，否则用第一组常数。遂可取 \(C_s=2L+1\) 对一切充分大的奇权成立。代回 (1) 即得所述三次上界。
