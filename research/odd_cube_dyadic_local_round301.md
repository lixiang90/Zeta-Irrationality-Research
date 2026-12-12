# 第301轮独审 · 一般正定修正的半秩整除与随机三角取整

固定任意奇数 \(s\ge3\)，仅反设 \(\zeta(s)=a/b,\ b>0\)。沿用[任务书](odd_cube_dyadic_charter_round301.md)的正偶数 \(D\)，\(d=s-1,\ n=D+1,\ N=n^d,\ e=D\mathbf1,\ L=4^{dD}=2^\lambda\)。本构造在原 Gram 配对上加一个有理正定矩阵，允许其不保留 Hankel 结构。保留原反转目标阵 \(J\)。取
\[
 r=(N-1)/2,\qquad m=N-r,\qquad
 (\log D)^2\le h\le\lambda,\quad h\in\mathbb Z .
\]
下述同一个确定构造有整数对称矩阵 \(A\)，令
\[
 Q(X)=\det\!\big((4^{-|i|-|j|}A_{ij})_{ij}+XJ\big),
 \qquad F(X)=\det(A+LXJ)=L^NQ(X).
\]
有精确等式
\[
 \operatorname{rank}_{\mathbb F_2} A=r,\quad
 t=\min_j v_2([X^j]F)=v_2(F(0))=hm,\quad
 H=L^2,\qquad g=L^N 2^{hm},\qquad u=L^N2^{-hm}.                    \tag{1}
\]
这里 \(H\) 为最小条目公分母，\(g\) 为 \(H^NQ\) 的整系数内容，\(u\) 为本原乘子。全部奇素数免费。更细的实处结算是
\[
 \boxed{\quad
 \log\big(uQ(\zeta(s))\big)
       =\frac m2\log(m/h)+O_s(N).
 \quad}                                                          \tag{2}
\]
因 \(m/h\to\infty\)，此值严格增长。若 \(h\asymp D\)，二处有 \(DN\) 量级的共同因子，但同一实处对数也增加 \(hm\log2+o(DN)\)。若 \(h=\lfloor D/\log D\rfloor\)，则保持原 \(-d\log4\) 实率。两种选择在 (2) 中的 \(N\log D\) 系数均为 \((d-1)/4\)，后一种另有 \(\tfrac14N\log\log D\) 项。[第300轮的平衡正测度](odd_cube_sync_rank_one_round300.md)在空奇素数集下的相应系数为 \(d/2\)。这里比较的是两套具体构造的次阶增长，未给出所有正定修正的下界。

## 一、目标为零的前半块

原矩阵为 \(C+\zeta(s)J\)，\(C\) 由 [U2](odd_cube_projection_round292.md) 的有理式计算。记 \(M_4=\operatorname{diag}(4^{|i|})\)。按字典序排列，取[整首一 Chebyshev 多项式](odd_cube_sync_audit_round300.md) \(P_0(u)=1,\ P_j(u)=2T_j((u-2)/2)\)（\(j>0\)）的张量积。令 \(U\) 为从单项式 \(u^i\) 到该基的整单位下三角矩阵。令
\[
 K=UJU^\mathsf T,\qquad R=U M_4 C M_4 U^\mathsf T,\qquad
 G=R+L\zeta(s)K.
\]
由 \(M_4 J M_4=LJ\)，\(G\) 是以 \(\prod_\nu P_{i_\nu}(4y_\nu)\) 为基的原正 Gram 矩阵。分块为前 \(r\) 项和后 \(m\) 项。前 \(r\) 个指标均满足 \(i<e-i\)，故 \(K_{11}=0\)，\(R_{11}=G_{11}\)。实际矩阵 \(G\) 的算子范数为 \(D^{O_s(1)}\)，见下面的上界。

先构造奇行列式的整数阵 \(B\)，满足
\[
 B\equiv I\pmod2,\qquad B-G_{11}\succeq\tfrac12 I,
 \qquad \|B\|\le D^{O_s(1)},\qquad \log\det B=o(N).                 \tag{3}
\]
这是为了避免在前半块支付逐行的 \(\log D\) 费用。按 U4 的正密度上界并对锚变量积分，\(G\preceq C_s(D+1/s)^{-1}V^{\otimes d}\)，其中
\[
 V_{ij}=\int_0^1 P_i(4y)P_j(4y)y^{1/s-1}\,dy .
\]
将一维指标 \(0,\ldots,D\) 分成连续段，每段长度不超过 \(w=\lfloor D^{1/(4d)}\rfloor\)，除末段均长 \(w\)。记 \(\mathcal B\) 为段集，\(Z=\sum_{I\in\mathcal B}\mathbf1_I\mathbf1_I^\mathsf T\)。取 \(y=(1-\cos\theta)/2\)，\(0<\theta<\pi\)。此时
\[
 P_j(4y)=2(-1)^j\cos(j\theta)\qquad (j>0).                        \tag{4}
\]
将符号与常数纳入分段和后有
\[
 E=\operatorname{diag}(1,-2,2,-2,\ldots),\qquad
                    V\preceq C_s(w^2 I+n E Z E).                  \tag{5}
\]
以下使用 (5)。对向量 \(x\)，令 \(a=Ex\)。把 \(a\) 正交分成逐段常数部分和逐段和为零的 \(a'\)。常数部分的余弦和绝对值不超过各段和绝对值之和，平方至多 \(n\,a^\mathsf T Z a\)。权的总质量为 \(s\)。对 \(a'\)，其复指数和为 \((1-\exp(i\theta))\sum_j b_j\exp(ij\theta)\)，\(b_j\) 是逐段前缀和，\(\sum_j|b_j|^2\le w^2\|a'\|^2\)。权函数 \(y^{1/s-1}(dy/d\theta)\) 乘 \(|1-\exp(i\theta)|^2\) 一致有界。取实部并用有限傅里叶正交，得到 (5)。

将 (5) 张量展开，纯单位阵项乘 \(C'_s/(D+1/s)\) 后为 \(O_s(D^{-1/2})I\)。其余各项均是整数正半定阵，秩之和为 \(O_s(N/w)\)，算子范数至多为 \(D^{O_s(1)}\)。取它们的和在前半块的压缩为 \(Z_*\)。对充分大 \(D\)，取 \(B=I+2Z_*\) 即满足 (3)。所有选择都只用整数，所用固定比较常数不进入构造。

## 二、二进 Schur 补同时规定全部系数的内容

在上述整基上取
\[
     A'=\begin{pmatrix}B&C_1\\ C_1^\mathsf T&C_2\end{pmatrix},
     \qquad A=U^{-1}A'U^{-\mathsf T}.
\]
取整数阵 \(C_1\) 逐项舍入 \(R_{12}\)，允许一处再加 1，故误差 \(E_1=C_1-R_{12}\) 有界。取 \(M=2^{h+1}\)。下块规定
\[
              C_2\equiv C_1^\mathsf T B^{-1}C_1+2^h I
                         \pmod M .                                \tag{6}
\]
因 \(\det B\) 奇，(6) 有对称整代表。模 2 时 \(A'=\binom I{C_1^\mathsf T}(I\ C_1)\)，秩准确为 \(r\)。写 \(U^{-\mathsf T}\mathbf e_e=(x,y)^\mathsf T\)，末坐标 \(y_m=1\)。则 \(A_{ee}\equiv\|x+C_1 y\|^2\bmod2\)，在 \(C_1\) 末列第一行加 1 可以翻转奇偶。固定使 \(A_{ee}\) 为奇的选择，故确有 \(H=L^2\)。

在二进整环上作常数的整可逆合同，把 \(A'\) 化为 \(B\oplus(C_2-C_1^\mathsf T B^{-1}C_1)\)。变换后的 \(LXK\) 仍逐项被 \(2^h\) 整除。故每个系数均含 \(2^{hm}\)，而常数项除以此幂为单位。首项为 \(\pm L^N\)，所以没有其他内容。这证明 (1)，对 \(h=\lambda\) 也成立。

## 三、实 Schur 补的受控取整

先证取整引理。给定任意实对称 \(m\) 阶矩阵 \(Y_0\)，指定 \(S-Y_0\) 逐项为整数。令 \(\tau=\lceil4\sqrt{m/h}\rceil\)。存在满足此条件的正定 \(S\)，使
\[
       \tau^m\le\det S\le(\tau+1)^m,\qquad
              \|S^{-1}\|\le m\exp(h/16).                          \tag{7}
\]
只用有理输入时可用有理运算和有限搜索。按行构造 \(S=V_0\Delta V_0^\mathsf T\)，其中 \(V_0\) 单位下三角，\(\tau\le\Delta_{ii}<\tau+1\)。在第 \(i\) 行按 \(j=1,\ldots,i-1\) 的顺序，选 \(S_{ij}\in(Y_0)_{ij}+\mathbb Z\)，使
\[
       (V_0)_{ij}=\frac{S_{ij}-\sum_{k<j}(V_0)_{ik}\Delta_{kk}(V_0)_{jk}}
                              {\Delta_{jj}}
\]
为条件均值零的随机量，且绝对值至多 \(1/\tau\)。这是在分子取零所需实数两侧的相邻可行点之间作无偏舍入。再选 \(S_{ii}\) 使对角枢轴落入指定半开区间。这已保证行列式界。

记 \(v_i\) 为 \(V_0^{-1}\) 的第 \(i\) 行，则 \(v_i=\mathbf e_i^\mathsf T-\sum_{j<i}(V_0)_{ij}v_j\)。给定前面各行，本行各项的交叉期望为零，因为较晚抽取的系数在给定所有较早选择后均值为零。因此
\[
 \mathbb E\|v_i\|^2\le1+\tau^{-2}\sum_{j<i}\mathbb E\|v_j\|^2
 \le (1+\tau^{-2})^{i-1}.
\]
于是存在 \(\|V_0^{-1}\|_F^2\le m(1+\tau^{-2})^m\) 的选择。以此有理上界为搜索条件，得到 (7)，不需要检验超越数。

取 (6) 的任意整数对称代表 \(C_2^*\)，令 \(E_0=B-R_{11}\)，并取
\[
      Y_0=(C_2^*-R_{22}-E_1^\mathsf T E_0^{-1}E_1)/M,\qquad
      C_2=C_2^*+M(S-Y_0).
\]
则 \(A'-R\) 的左上块是 \(E_0\succeq\tfrac12 I\)，其 Schur 补恰为 \(MS\succ0\)。因此原配对所加的是有理正定修正。对实际评价，\(A'+L\zeta(s)K\) 的左上块为 \(B\)，其 Schur 补为
\[
 MS+E_1^\mathsf T E_0^{-1}E_1+G_{22}
       -(G_{12}+E_1)^\mathsf T B^{-1}(G_{12}+E_1).
\]
后面三项的范数均至多 \(D^{O_s(1)}\)。由 (7) 和 \(h\ge(\log D)^2\)，它们相对 \(MS\) 的算子误差为 \(o(1)\)。由 (3) 及 (7)，
\[
 \log F(\zeta(s))=m(h+1)\log2+m\log\tau+O_s(N).
\]
代回 (1) 即得 (2)。全部取整在有理数据上进行，未用 \(\zeta(s)\) 的数字。反设下再加 \(N\log b\)，对本族不可能使所得整数趋零。

三角取整的损失来自 (7) 用单行二阶矩界控制整个逆矩阵。把枢轴直接改为常数只给 \(\exp(O(m))\) 的逆范数上界，超过 \(M\) 所能支付的 \(2^{O(D)}\)。这没有排除其他同余代表取得更小的枢轴和更好的条件数。
