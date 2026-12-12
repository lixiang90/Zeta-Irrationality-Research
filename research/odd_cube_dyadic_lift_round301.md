# 大秩二进提升与实际正测度

对固定奇权 \(s\ge3\)，设 \(d=s-1\)。以下改变[第300轮](odd_cube_sync_round300.md)的测试空间，改用 \(N=2m\) 个成对的多项式。保留单值投影，在原正积分上另加非负有理原子测度。不把新空间的内容套到旧全盒上。

## 1. 参数与结论

取 \(D\) 为充分大的 4 的倍数，令
\[
 \lambda=2dD,\quad L=2^\lambda,\quad
 l=\lfloor\sqrt{\log_2 D}\rfloor,\quad B_0=2^l,\quad M=B_0^6 .
\]
令 \(f\) 为不超过 \(\sqrt l\) 的最大阶乘，取 \(m=f\lfloor l/(8f)\rfloor\)。于是 \(m\sim l/8\)，每个固定正整数最终都整除 \(m\)，且 \(M^m\le D^{3/4}\)。可选
\[
               k=D/2\quad\text{或}\quad k=\lceil\sqrt D\rceil .
\]
设 \(J=\left(\begin{smallmatrix}0&I_m\\ I_m&0\end{smallmatrix}\right)\)。我们构造整对称阵 \(A\)，记
\[
 Q(X)=\det(A/L+XJ),\qquad F(X)=L^N Q(X).
\]
对同一个铅笔有
\[
 \begin{split}
 &\operatorname{rank}_{\mathbb F_2}A=m,\qquad (JA)^2\equiv0\pmod{2^k},\\
 &v_2([Z^j]\det(A+ZJ))\ge k(N-j)\qquad(0\le j\le N),\\
 &v_2(\det A)=t=\min_j v_2([X^j]F)=kN,\\
 & H=L,\quad g=2^{kN},\quad u=H^N/g=2^{(\lambda-k)N}.
 \end{split}                                                       \tag{1}
\]
这里 \(v_2(0)=+\infty\)，\(H\) 是条目最小公分母，\(g\) 是 \(H^N Q\) 的全部系数的正最大公因数。两端取等，故全部二进 Newton 斜率相同。在实处
\[
 \log Q(\zeta(s))=-(\lambda-k)N\log2+O_s(N\log B_0).
                                                                    \tag{2}
\]
所以 \(k=D/2\) 的主阶共同整除同时伴随实处主阶损失。取 \(k=\lceil\sqrt D\rceil\) 时保持原来的每 \(DN\) 实率，仍有超过 \(N\log D\) 阶的额外二处内容。实际次阶取决于指定数，见[整数下界与二进逼近](odd_cube_dyadic_limit_round301.md)。

## 2. 成对投影和有理输入

用[第292轮 U1–U4](odd_cube_projection_round292.md)的 \(\mathcal L_s\)，令 \(Y=\prod_{a=1}^s y_a\)。原正泛函取为 \(\mathcal L_s(Y y_s^D\,\cdot)\)，只在前 \(d\) 个变量上测试。乘 \(Y\) 使所有指数同时加一，等指数判别不变。U4 表明自由变量边缘测度相对于 Lebesgue 测度的密度至多 \(C_s/D\)，因为 \(Y\rho_s(Y)\le C_s\)。写 \(u_a=4y_a\)，定义首一整多项式
\[
 P_0(u)=1,\qquad P_j(u)=2T_j((u-2)/2)\quad(j>0).
\]
它们在 \([0,4]\) 上的绝对值至多 2，整性由三项递推得到。令 \(b_0=D/4,\ a_j=M^j,\ 1\le j\le m\)。前、后两组多项式为
\[
 p_j=P_{b_0}(u_1)P_{a_j}(u_1)P_{D-a_j}(u_2),\qquad
 q_j=P_{D-b_0-a_j}(u_1)P_{a_j}(u_2)\prod_{t=3}^d P_D(u_t).
\]
前组两两相乘的第一轴次数小于 \(D\)，后组的第二轴次数小于 \(D\)。交叉项 \(p_iq_j\) 的前两轴次数为 \(D+a_i-a_j,D+a_j-a_i\)。故只有 \(i=j\) 时各轴均能取 \(D\)，其系数恰为 \(L\)。由 U2 可得未归一化的 Gram 矩阵
\[
                     G=R+L\zeta(s)J,\qquad
                     0\prec G\preceq C_s N D^{-1} I .                \tag{3}
\]
其中 \(R\) 由有限有理运算确定。上界用各基函数一致有界与迹估计，下界用不同的首单项式及正密度。两组多项式以后均除以同一个整数 \(\sqrt L\)。此选择使 \(H=L\)，区别于全盒单项式的 \(H=L^2\)。

## 3. 模二半秩与全部系数

取整对称 \(m\) 阶矩阵 \(T,Y_1\)，要求 \(Y_1\equiv I\pmod2\)。置
\[
 C=2^{k-1}T,\qquad
 A=\begin{pmatrix}I&C\\ C&C^2+2^{2k}Y_1\end{pmatrix},\qquad
 S(z)=Y_1-zT-z^2I .
\]
模 2 时 \(A=\operatorname{diag}(I,0)\)。写 \(E=C^2+2^{2k}Y_1\)，则 \((JA)^2\) 的四块为 \(C^2+E,\ CE+EC,\ 2C,\ C^2+E\)，均被 \(2^k\) 整除。取左上块的 Schur 补，有恒等式
\[
 \det(A+ZJ)=\det(2^{2k}Y_1-2ZC-Z^2 I)
           =2^{kN}\det S(Z/2^k).                                  \tag{4}
\]
故所有系数满足 (1)，常数项除尽后为奇数，首项为单位。令 \(Z=LX\)，则 \(F\) 首项为 \(\pm L^N\)，没有奇素数内容。又 \(A_{11}=1\)，给出准确 \(H\)。这一步使用了精确提升，单独的模二幂零不足以推出 (4)。

**区分幂零与二次提升。** 一般地，若整对称阵 \(A=\left(\begin{smallmatrix}B&C\\C^\mathsf T&E\end{smallmatrix}\right)\) 的 \(B\) 在二处可逆，写 \(U=B^{-1}C,\ V=E-C^\mathsf T B^{-1}C\)。那么
\[
  \det(A+ZJ)=\det B\,\det(V-Z(U+U^\mathsf T)-Z^2 B^{-1}).
\]
用右上块为 \(-U\) 的单位上三角分块矩阵作合同，\(AJA\) 化成
\(\left(\begin{smallmatrix}B(U+U^\mathsf T)B&BV\\ VB&0\end{smallmatrix}\right)\)。
故 \((JA)^2\equiv0\bmod 2^k\) 等价于 \(U+U^\mathsf T,V\) 都被 \(2^k\) 整除。只令 \(V=2^k I,\ U=0,\ B=I\) 时仍然模二半秩，然而 \(t=km\)。本构造使 \(V=2^{2k}Y_1\)，这才把准确深度从 \(km\) 推至 \(2km\)。

**不重复记账。** 本构造中末 \(m\) 行列分别已有 \(2^{k-1}\) 的整因子，合计 \(2^{(k-1)N}\)。将其先提出后，余下的二处内容只有 \(2^N\)。式 (1) 是相对于指定 \(H\) 的全部内容，不能把可由行列提取的部分再算成独立于尺度的算术收益。决定能否反证的是 (4) 与实处一起归一化后的 \(\det S(w)\)。

## 4. 只用有理数选择矩阵

设 \(w=2^{\lambda-k}\zeta(s)\)，实际选择使用有理数 \(w_0=-R_{1,m+1}/2^k\)。由 (3)，\(|w-w_0|\le C_s N/(D2^k)\)。在满足
\[
 \|T+2w_0 I\|_{\rm op}\le B_0,\qquad
 B_0^{-1}I\preceq S(w_0)\preceq B_0 I                              \tag{5}
\]
的候选中取 \(\det S(w_0)\) 最小者，同值按固定字典序取首个。集合有限且非空，例如取 \(T=t_0 I\)，\(t_0\) 最靠近 \(-2w_0\) 的整数；取 \(Y_1=y_0 I\)，\(y_0\) 为使 \(y_0-w_0t_0-w_0^2\in[1,3)\) 的奇数。正半定性可用有理主子式检查。无须假定可高效搜索。

由
\[
 S(w)-S(w_0)=-(w-w_0)(T+2w_0 I)-(w-w_0)^2 I
\]
得对全部候选一致地
\[
 \log\det S(w)-\log\det S(w_0)=O_s(m B_0^2 N/(D2^k))=o(1).
                                                                    \tag{6}
\]
特别地 \(S(w)\succ0\)。式 (4) 给出 \(uQ(\zeta(s))=\det S(w)\)，从而有 (2)。\(w_0\) 实际编码了目标值的高精度有理逼近。这里没有从 \(R\) 的有理性推出该逼近的二进数字具有任何特殊分布。

## 5. 在原正泛函上实现所选矩阵

首先证明所需差矩阵正定。记 \(P=\operatorname{diag}(I,2^{-k}I)\)，\(U=T/2+w I\)。直接计算
\[
 P(A+L\zeta(s)J)P=
 \begin{pmatrix}I&U\\U&U^2+S(w)\end{pmatrix}.
\]
由 (5)–(6)，\(\|U\|=O(B_0)\)，\(S(w)\succeq(2B_0)^{-1}I\)。用单位三角分解及其逆，最小特征值至少 \(c B_0^{-3}\)，最大特征值至多 \(C B_0^2\)。扣除 (3) 的 \(PGP\) 后，充分大时仍有
\[
         c' B_0^{-3}I\preceq W=P(A-R)P\preceq C' B_0^2 I .           \tag{7}
\]

下面说明 \(A-R\) 确实能由非负有理原子测度给出。设
\[
     v(y)=(2^k p_1,\ldots,2^k p_m,q_1,\ldots,q_m)^\mathsf T .
\]
对任一实单位向量 \(v_*\)，存在有理节点 \(y\in(0,1)^d\) 使
\[
                     \|v(y)-v_*\|\le C_s\sqrt m/M .                \tag{8}
\]
为证此式，令 \(u_a=2+2\cos\theta_a\)，除前两轴外先取 \(\theta_a=0\)。逐对选角 \(\alpha_j,\beta_j\)，使给定分量为
\[
       (-4\cos\alpha_j\sin\beta_j,\ -2^d\sin\alpha_j\cos\beta_j).
\]
可行性由正弦和差公式得到，因为两个缩放分量的绝对值之和小于 1。先指定 \(M^j\theta_1,M^j\theta_2\) 模 \(2\pi\) 分别在这些角的 \(2\pi/M\) 内，只需在 \(\theta_a/(2\pi)\) 的 \(M\) 进制展开中逐一选第 \(j+1\) 位。再将角度移到最近的网点使
\[
 b_0\theta_1\equiv\pi/2+2^{-k-1},\qquad D\theta_2\equiv\pi/2
 \pmod{2\pi}.
\]
各角改动 \(O(1/D)\)，故每个已指定频率的额外误差为 \(O(D^{-1/4})=o(1/M)\)。于是 \(2^k P_{b_0}(u_1)=-1+O(2^{-2k})\)，且 \((D-b_0)\theta_1=3b_0\theta_1\) 模 \(2\pi\)，代回给出上面两分量，逐项误差 \(O_s(1/M)\)。用连续性将所有 \(y_a\) 逼近到有理内点即得 (8)。节点所需精度可依赖 \(D,k\)。

对单位球面取有限的 \(1/M\) 网，按 (8) 取有理节点。若实对称 \(Z\) 的算子范数为 1 且所有选中节点满足 \(v^\mathsf T Z v\ge0\)，则 \(\lambda_{\min}(Z)\ge -O_s(\sqrt m/M)\)，故 \(\lambda_{\max}(Z)=1\)。于是
\[
 \operatorname{tr}(ZW)\ge c' B_0^{-3}-O_s(m^{3/2}B_0^2/M)>0 .
\]
有限生成闭凸锥的分离定理给 \(W=\sum_j b_j v(y_j)v(y_j)^\mathsf T\)，\(b_j\ge0\)。取支撑最少的表示，外积线性无关，故有理数据保证 \(b_j\) 有理。还原 \(P\) 后，在原自由坐标测度上加权为 \(2^{2k} b_j\) 的相应原子，恰好得到 \(A-R\)。这也给出通过枚举有理点和线性方程组的有限终止实现。

结论是在这个压缩的多项式空间上实现真实矩配对。它不规定整个单项式盒的系数内容，也没有把正原子的权重或高度当成另一个行列式的节省。
