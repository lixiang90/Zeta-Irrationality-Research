# 第301轮 · 反设校准到有界正整数

**范围。** 本文只在反设 \(\zeta(s)=a/b\) 下，以这两个整数定义修正。因而下面是检查净费用的校准，不能拿这种选择证明无理性。特别地，完整清整后的值始终为正整数，不能趋零。允许给原正配对加一般有理正定阵，不要求修正只依赖指标和。

固定奇数 \(s\ge3,\ d=s-1\)，取正偶数 \(D\to\infty,\ n=D+1,\ N=n^d,\ r=(N-1)/2,\ m=r+1,\ L=2^\lambda=4^{dD}\)。设 \((a,b)=1,\ b=2^\tau B>0\)，\(B\) 奇。记
\[
       c=L a/2^\tau,\qquad (\log D)^3\le h\le\lambda-\tau,
       \qquad h\in\mathbb Z .
\]
有整对称矩阵 \(A\)，记
\[
 F(X)=\det(A+LXJ)=L^NQ(X),\qquad
 Q(X)=\det\big((4^{-|i|-|j|}A_{ij})_{ij}+XJ\big).
\]
反转阵 \(J\) 仍为 \(\mathbf1_{i+j=e}\)，\(e=D\mathbf1\)。对充分大 \(D\)，下列结论同时成立：
\[
\begin{gathered}
 \operatorname{rank}_{\mathbb F_2} A=r,\qquad
 \min_j v_2([X^j]F)=v_2(F(0))=hm,\qquad
 H=L^2,\qquad g=L^N2^{hm},\qquad u=L^N2^{-hm},\\
 \boxed{\quad B^N\,2^{-hm} F(a/b)=w,\quad
  1\le w\le 2B,\quad w\ \text{奇},\quad
            w\equiv 2^{-hm} c^N\pmod B .\quad}
\end{gathered}                                                    \tag{1}
\]
这里 \(H\) 是实际条目公分母，\(g\) 是 \(H^N Q\) 的系数内容。等式中 \(B^N\) 已是 \(2^{-hm}F(a/b)\) 的**最小**正清整乘子，因 \(w\) 与 \(B\) 互素。使用 \(b^N\) 清整得到 \(2^{\tau N}w\)。当 \(B=1\) 时 \(w=1\)。\(h=o(D)\) 时保留原 \(-d\log4\) 实率。

## 实处与目标块

在 [U1](odd_cube_projection_round292.md) 的被积多项式中统一乘 \(y_1\cdots y_s\)，即各指数同时加 1。由 U2，等指数条件完全不变，新增有理部分仍可用有限部分分式计算。这是本文的正测度起点。记 \(U\) 为[整首一换基](odd_cube_dyadic_local_round301.md)中从 \(u^i\) 到 \(\prod_\nu P_{i_\nu}(u_\nu)\) 的整单位下三角阵，\(u_\nu=4y_\nu\)，\(P_0=1,\ P_j(u)=2T_j((u-2)/2)\) 对 \(j>0\)。令 \(K=UJU^\mathsf T\)。换基并乘行列尺度后的真实正 Gram 矩阵为 \(G=R+L\zeta(s)K\)，\(R\) 有理。由 U4，统一平移后的密度有固定上界。锚变量积分给 \(1/(D+1)\)，自由变量上 Lebesgue 测度被反正弦测度的固定倍数控制，故
\[
                      0\prec G\preceq C_s I/n .                   \tag{2}
\]

按字典序把前 \(r\) 个指标分在第一组，其余 \(m\) 个在第二组，将唯一的中央指标 \(e/2\) 在第二组中置于末尾。下文作此排列，用 \(U\) 表示已相应排列行的换基阵。由首一性和支撑，
\[
            K=\begin{pmatrix}0&P\\ P^\mathsf T&K_2\end{pmatrix},
       \qquad P=(P_1,\ 0),\quad (K_2)_{mm}=1 .
\]
确实，前组与中央的指标和小于 \(e\)，前组内部亦然。中央自配对只有两个首项能取到 \(e\)。后半非中央指标按逆序排列后，\(P_1\) 成为单位三角阵，特别有 \(\det P_1=\pm1\)。因 \(N\) 是奇数的平方，\(r\) 是偶数。

## 指定实际 Schur 补

先取 \(B_0=I_r\)。下文亦允许 \(B_0\equiv I_r\bmod 2B^2\) 为范数至多多项式且 \(B_0\succeq I_r\) 的整正定阵。取整数阵 \(T\equiv cP\bmod B^2\)，每项大小 \(O_b(1)\)。取正定整阵 \(W\) 满足
\[
  W\equiv 2^{-h}\big(BcK_2-c^2P^\mathsf T P\big)\pmod{B^2},
  \qquad \det W=B w,\qquad
  \|W^{-1}\|\le\exp(O_b(\log^2 N)).                              \tag{3}
\]
下一节证明这一选择总可行。定义所需实际矩阵
\[
 \mathcal M=\begin{pmatrix}
 B_0&B_0 T/B\\
 T^\mathsf T B_0/B&(T^\mathsf T B_0 T+2^h W)/B^2
 \end{pmatrix},\qquad
 A'=\mathcal M-(c/B)K,\qquad
 A=U^{-1}A'U^{-\mathsf T}.
\]
式 (3) 和 \(T\) 的余类保证 \(A'\) 整。因 \(c/B=L\zeta(s)\) 用了反设，真实矩阵恰为 \(\mathcal M\)。其 Schur 补为 \(2^h W/B^2\)，最小特征值超过任意固定的 \(D\) 次幂。由 (2)，\(\mathcal M-G\) 左上块至少为 \(I/2\)。其余各块除 \(2^h W/B^2\) 之外均为多项式范数，故 Schur 补严格正定，得到 \(A'-R\succ0\)。这确为有理正定修正。

由于 \(2^h\mid c\)，在二进整数上 \(A'\bmod2\) 为 \(\binom I{T^\mathsf T}(I\ T)\)，秩为 \(r\)。写 \(U^{-\mathsf T}\mathbf e_e=(x,y)^\mathsf T\)。\(y\) 中对应原指标 \(e\) 的位置为 1。下文同时选定 \(T\bmod2\) 使 \(\|x+T y\|^2\) 为奇数，故 \(A_{ee}\) 为奇数，得到 \(H=L^2\)。

为验全部系数，写
\[
      A'+LXK=\mathcal M+(LX-c/B)K .
\]
用二进整可逆的常数合同将 \(\mathcal M\) 化为 \(B_0\oplus 2^h W/B^2\)。由于 \(LX-c/B\) 被 \(2^h\) 整除，后 \(m\) 行都可提出 \(2^h\)。为保证**常数项**也精确达到 \(hm\)，在 \(h=\lambda-\tau\) 时另需检查 \(c/2^h\) 的奇偶，见下文。无论是否在端点，直接代入 \(a/b\) 得
\[
   2^{-hm}F(a/b)=\frac{\det B_0\det W}{B^{2m}}
                =\frac{\det B_0\, w}{B^N}.                       \tag{4}
\]

## 有界行列式的整提升

若 \(B=1\)，可直接取 \(W=I,\ w=1\)。以下在 \(\mathcal R=\mathbb Z/B^2\mathbb Z\) 上运算。设 \(\nu=-2^{-h}c^2,\ \rho=2^{-h}c\)，两者为单位。令 \(P_0=\operatorname{diag}(P_1,1)\)。将 (3) 的目标余类用 \(P_0^{-1}\) 作合同，得到
\[
     \begin{pmatrix}\nu I_r+B V&Bz\\ Bz^\mathsf T&B\rho\end{pmatrix}
     =E^\mathsf T\operatorname{diag}(\nu I_r,B\rho)E,\quad
     E=\begin{pmatrix} I+B V/(2\nu)&Bz/\nu\\0&1\end{pmatrix}.
\]
这里 \(V\) 对称，等式用到 \(B^2=0\) 于 \(\mathcal R\)。

在 \(\mathcal R\) 上可取 \(x_0^2+y_0^2=\nu\)。对每个 \(p\mid B\)，平方集与 \(\nu\) 减平方集的大小均为 \((p+1)/2\)，必相交。两坐标中至少一个不被 \(p\) 整除，沿该坐标逐位提升，再作 CRT。用 \(r/2\) 份矩阵
\(\left(\begin{smallmatrix}x_0&-y_0\\ y_0&x_0\end{smallmatrix}\right)\) 组成块对角阵 \(O\)。于是
\[
 V_0=\operatorname{diag}(O,1)E P_0,\qquad
 \delta=\det V_0,\qquad
 V_1=\operatorname{diag}(I_r,\delta^{-1}) V_0\in SL_m(\mathcal R).
\]
取 \(1\le w\le2B\) 中满足 \(w\equiv\rho\delta^2\bmod B\) 的奇数。因 \(\delta^2\equiv\nu^r\bmod B\)，这恰是 (1) 的同余。此时
\[
    V_1^\mathsf T\operatorname{diag}(I_r,Bw)V_1
       \equiv 2^{-h}(BcK_2-c^2P^\mathsf T P)\pmod{B^2}.             \tag{5}
\]

说明 \(V_1\) 如何提升到整行列式 1 的矩阵 \(\widehat V\)，且其范数与逆范数均为 \(\exp(O_b(\log^2 m))\) 以内。为便于核验，给出一般证明。逐个 \(p^\ell\Vert B^2\) 在局部环上分解，最后用 CRT 使各分解在其他素幂处为恒等。

* 模 \(p\) 可逆保证每步高斯消元都能在当前列找到单位主元。作带符号的行置换后，矩阵可分解为单位下三角、行列式为 1 的可逆对角、单位上三角三因子。可先在模 \(p\) 上找到使全部顺序主子式非零的行排列，再把符号补为行列式 1。
* 单位三角矩阵递归从中间二分。例如上三角矩阵写成 \(\operatorname{diag}(A_1,A_2)\left(\begin{smallmatrix}I&A_1^{-1}C\\0&I\end{smallmatrix}\right)\)。每一层的不交剪切块同时用 CRT 取有界整数代表，故整行列式 1，范数及逆范数 \(O_b(m)\)。深度 \(O(\log m)\)。
* 行列式 1 的对角阵 \(\operatorname{diag}(d_i)\) 是相邻坐标上的 \(\operatorname{diag}(t_i,t_i^{-1})\) 之积，\(t_i=d_1\cdots d_i\)。奇偶边各成一组不交块。带符号的行置换亦只需有界组：每个轮换是两个反射的复合，所以任意置换是两个对合的复合。将每一对换实现为行列式 1 的带符号对换，余下符号差并入行列式 1 的对角阵。
* 所需二阶块均可由固定数目的初等剪切实现。取 \(U(t)=\left(\begin{smallmatrix}1&t\\0&1\end{smallmatrix}\right)\) 和 \(V(t)=U(t)^\mathsf T\)，则 \(U(t)V(-t^{-1})U(t)=\left(\begin{smallmatrix}0&t\\-t^{-1}&0\end{smallmatrix}\right)\)，再乘 \(t=1\) 所得矩阵的逆即为所需对角阵。各剪切参数在其他素幂处取零，故每层可整提升。

因 \(B\) 固定，合用各局部分解仍满足所述范数上界。所有剪切参数还可同时取偶数，使 \(\widehat V\equiv I\bmod2\)。取 \(W=\widehat V^\mathsf T\operatorname{diag}(I_r,Bw)\widehat V\)，则正定且满足 (3)，并有 \(W\equiv I\bmod2\)。

## 二处端点的常数项与条目

用右上块为 \(-T/B\) 的单位上三角分块矩阵消去 \(\mathcal M\) 的交叉项。此合同将 \(K\) 的右下块变成
\[
        K_2-(T^\mathsf T P+P^\mathsf T T)/B.
\]
在 \(X=0\) 的变换后矩阵中将后 \(m\) 行各除 \(2^h\)。左上块模 2 为 \(I\)，右上块模 2 为零，右下块模 2 为
\[
             I_m+\varepsilon(K_2+T^\mathsf T P+P^\mathsf T T),
             \qquad \varepsilon=c/2^h\bmod2.                       \tag{6}
\]
若 \(\varepsilon=0\) 此块已经可逆。若 \(\varepsilon=1\)，其对角向量是 \(v=\operatorname{diag}(I_m+K_2)\ne0\)。事实上 \(K=UJU^\mathsf T\) 在模 2 下的对角是 \(U\) 的中央列。取中央指标某一坐标增加 1，对应的中央系数含因子 \([u^{D/2}]P_{D/2+1}(u)=-2(D/2+1)\)，为偶数。因此 \(v\) 至少有一个 1。选可逆矩阵 \(M_1\) 使 \(M_1^\mathsf T\mathbf1=v\)，则 \(M_1^\mathsf T M_1\) 是该对角的可逆对称阵。因为 \(P=(P_1,0)\) 且 \(P_1\) 可逆，\(P^\mathsf T T\) 遍历末行零的全部矩阵，它与转置之和遍历对称零对角阵。故可使 (6) 等于 \(M_1^\mathsf T M_1\)。

还可在模 2 下把 \(T\) 增加 \((P_1^{-\mathsf T}Z,0)\)，其中 \(Z\) 为任意对称阵。这不改变 (6)。写 \(y=(y_1,y_2)\)，其中 \(y_1\in\mathbb F_2^r\) 非零，因原指标 \(e\) 在这部分。于是 \(\|x+T y\|^2\bmod2\) 的变化量为
\(\mathbf1^\mathsf T P_1^{-\mathsf T}Z y_1\)，能任取 0 或 1。确实，对称 \(Z\) 可把固定非零向量 \(y_1\) 送到任意向量，换基到第一坐标后指定首列即可。联立此余类和原模 \(B^2\) 余类仍给有界整数代表。这证明常数项除 \(2^{hm}\) 为奇数，同时给 \(A_{ee}\) 的奇性。结合 (4) 与首项 \(\pm L^N\)，得 (1)。

## 保留未平移原测度的变体

若要求支配未作统一平移的原 \(G\)，取[局部证明式 (3)–(5)](odd_cube_dyadic_local_round301.md)的 \(B_0=I+2B^2 Z_*\)。它仍有 \(B_0-G_{11}\succeq I/2\) 及 \(\log\det B_0=o(N)\)。前述构造逐项成立，(1) 最后一行的清整结果由 (4) 改为 \((\det B_0)w\)，与 \(B\) 互素。其对数为 \(o(N)\)，不再主张该变体的整数有界。统一平移版和未平移版都依赖于给定的有理反设，未提供趋零机制。
