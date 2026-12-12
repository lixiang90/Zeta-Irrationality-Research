# 保留各段分母层数的多素数共同整除

这里允许给原 Gram 矩阵加一个有理正定矩阵。原反转目标矩阵 \(J\) 和正性保留，新增项未必只依赖 \(i+j\)，因此不保证是同一立方体上的矩。若要求保留这一 Hankel 结构，见[反正弦矩方案](odd_cube_sync_audit_round300.md)。两者各自结算。下文的共同整除发生在同一个新铅笔的最小条目公分母下，不能移用于[第299轮的旧权](odd_cube_content_full_round299.md)。

## 逐素数结论

取 \(s=7,d=6,\ D\) 为正偶数，\(\mathcal I=[0,D]^d\cap\mathbb Z^d,\ N=(D+1)^d\)。写 \(J_{ij}=\mathbf1_{i+j=D\mathbf1}\)。选[第298轮六伸缩](odd_cube_linear_six_round298.md)或[第299轮全段权](odd_cube_content_full_round299.md)的原序正 Gram 铅笔
\[
                       G(X)=C+\sigma XJ,\qquad \sigma=-1 .
\]
也可以用七伸缩的 \(\sigma=1\)。只用到 \(C\) 有理、\(G(\zeta(7))\) 来自正测度且质量有界。取素数集
\[
 \mathcal P=\{6D<q\le78D\},\quad
 \mathcal S=\{6D<q\le12D\},\qquad R=\prod_{q\in\mathcal S}q .
\]
与旧分段的有界端点差不影响费率。下文构造 \(\widetilde C-C\succ0\)，使 \(\widetilde Q(X)=\det(\widetilde C+\sigma XJ)\) 的最小条目公分母 \(H\)、整多项式 \(H^N\widetilde Q\) 的系数正最大公因数 \(g\) 及本原乘子 \(u=H^N/g\) **同时**满足
\[
\begin{array}{c|ccc}
q\in\mathcal P&v_q(H)&v_q(g)&v_q(u)\\ \hline
q\in\mathcal S&7&7N-6r_q-1&6r_q+1\\
q\notin\mathcal S&6&6N-6r_q&6r_q .
\end{array}                                                       \tag{1}
\]
集外三者赋值皆为零。这里每个 \(r_q/N\) 一致趋于 \(\rho=6\log4/(6\cdot72)\)。特别是在上一轮最关心的 \(12D<q<69D\)，每个素数的 \(v_q(g)/N\) 一致趋于 \(6-6\log4/72=5.884475\ldots\)。任何固定有理评价的分母均受 \(b^Nu\) 控制，(1) 的精确性指多项式系数。事实上零评价已经取得全部 \(u\)。

## 确定分配

按总次数再按字典序排列 \(\mathcal I\)，按从小到大循环排列 \(\mathcal P\)，记 \(m=|\mathcal P|\)。每个 \(i\) 从循环序列接着取
\[
        k_i=\left\lfloor\frac{|i|\log4}{3\log(78D)}\right\rfloor
\]
个素数，\(|i|=\sum i_j\)。可用整数幂比较决定取整。令 \(M_i\) 为本行所取素数的三次幂之积。素数定理给 \(m\sim72D/\log D\)，每行最终都少于一圈。每个 \(q\) 出现的行数 \(r_q\) 与 \(\sum_i k_i/m\) 的差小于 1。由 \(2\sum_i |i|=dDN\) 即得上述一致极限。并且
\[
 M_i\le 4^{|i|},\qquad
 \log M_i=|i|\log4+O(D/\log D+\log D),\quad
 \frac{2\log\prod_i M_i}{DN}\to d\log4.                            \tag{2}
\]
因此每个素数确实分配到正比例的指标。

## 实处有界的整数换基

令 \(P_0=1,\ P_j(y)=2^{1-2j}T_j(2y-1)\ (j\ge1)\)。这些是首一有理多项式，张量 \(P_i\) 的实范数至多 \(2^d4^{-|i|}\)。对第 \(i\) 行从 \(M_i P_i\) 开始。对所有较早的 \(j\) 按逆序，把当前 \(y^j\) 系数改到最近的 \(M_j\) 倍数，方法是加上差值乘 \(P_j\)。每次改动的范数至多 \(2^{d-1}\)，且只触及尚未确定的系数。所得基函数范数为 \(O_d(N)\)，系数矩阵
\[
          U=L M,\qquad M=\operatorname{diag}(M_i),\qquad
          L\in{\rm GL}_N(\mathbb Z)
\]
中 \(L\) 单位下三角。系数均有 \(\exp(O_d(D+\log N))\) 上界，例如用 Chebyshev 递推估计系数绝对值之和。注意仅换基不会产生任何本原收益，必要步骤是以下的有理正定修正。

## 只用有理数据做修正

对每个 \(q\in\mathcal S\) 取首个 \(q\mid M_i\) 的行号 \(i(q)\)。定义对角矩阵 \(E\)，其中 \(E_{ii}=\sum_{i(q)=i}1/q\)。取整数 \(W=D^{d+3}\)，先把 \(UCU^t-E\) 各元素向下取整，再加 \(3NW I\) 和独立上三角数字 \(0,\ldots,W-1\) 对称填充的矩阵，所得整矩阵为 \(Z\)。令
\[
        A=Z+E,\quad \widetilde C=U^{-1} A U^{-t},\qquad
        B=\sigma UJU^t .
\]
由每行误差绝对值之和至多 \(NW\) 得
\[
   2NW I\preceq A-UCU^t\preceq4NW I .
\]
故 \(\widetilde C-C\succ0\)，可作为原配对上额外的正有理二次型。这里无需计算目标值。原测度质量有界及上述基函数范数给
\[
 2NW I\preceq A+\zeta(7)B\preceq(4NW+O_d(N^3))I.                     \tag{3}
\]

下列条件在同一 \(Z\) 上可同时满足。

* 对 \(q\in\mathcal S\)，删去行列 \(i(q)\) 后的 \(A\) 在模 \(q\) 下可逆。此时 \(v_q(\det A)=-1\)，因为仅该对角位置带一个 \(1/q\)。
* 对 \(q\in\mathcal P\setminus\mathcal S\)，要求 \(A\) 模 \(q\) 可逆，并在首个 \(q\mid M_i\) 的位置要求 \((L^{-1}AL^{-t})_{ii}\) 是单位。

验证存在性时，独立均匀取上述数字。每个模 \(q\) 的剩余类概率至多 \(p_*=1/q+1/W\)。对任一 \(r\) 阶待检对称矩阵和非零向量 \(x\)，固定一个 \(x_j\ne0\)。先给定不在第 \(j\) 行列的元素，矩阵乘 \(x\) 为零将逐个决定第 \(j\) 列的非对角元，最后决定对角元。该事件概率至多 \(p_*^r\)。按射影向量求和，总概率至多
\[
         \frac{q^r-1}{q-1}p_*^r\le \frac{\exp(Nq/W)}{q-1}.
\]
额外单位条件对 \(Z_{ii}\) 的系数为 1，失败概率至多 \(p_*\)。全体 \(O(D/\log D)\) 个素数合计失败概率 \(o(1)\)。因此取首个合格向量即可。有限的不适用前缀可以保留原矩阵。

## 准确赋值与临界净率

写 \(\widetilde C=M^{-1}L^{-1}AL^{-t}M^{-1}\)。在 \(\mathcal S\) 处 \(L^{-1}_{i(q),i(q)}=1\)，故该对角条目确实付七层，其他条目至多七层。其余素数用第二个条件得准确六层。另一方面
\[
    \widetilde Q(X)=\frac{\det(A+XB)}{(\prod_i M_i)^2}.
\]
因 \(B\) 整，分子的所有系数分母都整除 \(R\)，且常数项在 \(\mathcal P\) 的每一处都取到所需赋值。因此
\[
      H=\prod_{q\in\mathcal P} q^{6+\mathbf1_{q\in\mathcal S}},
 \qquad u=R(\prod_i M_i)^2,\qquad g=H^N/u .
\]
这是 (1)。以 \(DN\) 归一化，得到
\[
 \frac{\log H}{D}\to438,\qquad \frac{\log g}{DN}\to438-6\log4,\quad
 \frac{\log u}{DN}\to6\log4,\quad
 \frac{\log\widetilde Q(\zeta(7))}{DN}\to-6\log4 .
\]
最后一式由 (2)–(3) 得到。中间段的约分量超过单段必要条件，所有区间合计恰好相等。更细地，
\[
             u\widetilde Q(\zeta(7))
          =R\det(A+\zeta(7)B)\ge R(2NW)^N .
\]
故反设下再乘 \(b^N\) 也必然增长。这个下界使用了主动加入的正定修正。

## 任意指定奇权

同一证明对 \(d=s-1\)，任意固定 \(0<\alpha<\beta\) 且 \(\beta-\alpha>d\log4/3\) 成立。用 \(\alpha D<q\le\beta D\) 代替 \(\mathcal P\)，用 \(\beta D\) 代替取整式中的 \(78D\)，可任选其内一段为 \(\mathcal S\) 或令其为空。此时 \(r_q/N\to d\log4/[6(\beta-\alpha)]\)，所有素数的公式仍准确，实率和本原费用率相抵。固定每处六、七层是为了与权七比较。若将三次幂换成 \(k\) 次幂，则只需 \(\beta-\alpha>d\log4/k\)，两种层数为 \(2k,2k+1\)，每处剩余率仍为 \(d\log4/(\beta-\alpha)\)。
