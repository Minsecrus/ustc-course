---
title: "第 12 届全国大学生数学竞赛初赛（数学类 A 卷）试卷及参考解答"
---

# 第 12 届全国大学生数学竞赛初赛（数学类 A 卷）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-12-prelim-math-a) / [答案](/math/cmc/cmc-12-prelim-math-a-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-12-prelim-math-a-with-answers.pdf) · [⬇️ 下载 PDF（94 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-12-prelim-math-a-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-12-prelim-math-a/cmc-12-prelim-math-a.tex) · [🗂️ 原合集（第 14 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 146-151 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">N(0,0,1)</span> 是球面 <span class="tex-math">S:x^2+y^2+z^2=1</span> 的北极点. <span class="tex-math tex-display">A(a_1,a_2,0),\ B(b_1,b_2,0),\ C(c_1,c_2,0)</span> 为 <span class="tex-math">xOy</span> 面上不同的三点. 设连接 <span class="tex-math">N</span> 与 <span class="tex-math">A,B,C</span> 的三直线依次交球面 <span class="tex-math">S</span> 于点 <span class="tex-math">A_1,B_1,C_1</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求连接 <span class="tex-math">N</span> 与 <span class="tex-math">A</span> 两点的直线方程；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求点 <span class="tex-math">A_1,B_1,C_1</span> 三点的坐标；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>给定点 <span class="tex-math">A(1,-1,0),B(-1,1,0),C(1,1,0)</span>，求四面体 <span class="tex-math">NA_1B_1C_1</span> 的体积.</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 由直线的两点式方程，直接可得过 <span class="tex-math">N,A</span> 两点的直线方程为 <span class="tex-math tex-display">\frac{x}{a_1}=\frac{y}{a_2}=\frac{z-1}{-1}.</span></p>
<p>(2) 直线 <span class="tex-math">NA</span> 的参数方程为 <span class="tex-math tex-display">x=a_1t,\quad y=a_2t,\quad z=1-t</span> 将其代入球面方程，得 <span class="tex-math tex-display">(a_1t)^2+(a_2t)^2+(1-t)^2=1</span> 解得参数值为 <span class="tex-math">t=\dfrac{2}{a_1^2+a_2^2+1}</span> 或 <span class="tex-math">t=0</span>. 从容可得（原文如此）<span class="tex-math">A_1</span> 的坐标为 <span class="tex-math tex-display">A_1\left(\frac{2a_1}{a_1^2+a_2^2+1},\frac{2a_2}{a_1^2+a_2^2+1},\frac{a_1^2+a_2^2-1}{a_1^2+a_2^2+1}\right)</span> 同理可得 <span class="tex-math">B_1,C_1</span> 的坐标为 <span class="tex-math tex-display">\begin{aligned}
&amp;B_1\left(\frac{2b_1}{b_1^2+b_2^2+1},\frac{2b_2}{b_1^2+b_2^2+1},\frac{b_1^2+b_2^2-1}{b_1^2+b_2^2+1}\right)\\
&amp;C_1\left(\frac{2c_1}{c_1^2+c_2^2+1},\frac{2c_2}{c_1^2+c_2^2+1},\frac{c_1^2+c_2^2-1}{c_1^2+c_2^2+1}\right)
\end{aligned}</span></p>
<p>(3) 由 (2) 和已知坐标，代入可得 <span class="tex-math">A_1,B_1,C_1</span> 的坐标为 <span class="tex-math tex-display">A_1=\left(\frac23,-\frac23,\frac13\right),\quad B_1=\left(-\frac23,\frac23,\frac13\right),\quad C_1=\left(\frac23,\frac23,\frac13\right)</span> 所以，由向量混合积的几何意义，可得四面体体积为 <span class="tex-math tex-display">\begin{aligned}
V&amp;=\frac16\left|\left(\overrightarrow{NA_1},\overrightarrow{NB_1},\overrightarrow{NC_1}\right)\right|\\
&amp;=\frac16\left|\begin{vmatrix}
\dfrac23 &amp; -\dfrac23 &amp; \dfrac23\\[2ex]
-\dfrac23 &amp; \dfrac23 &amp; \dfrac23\\[2ex]
-\dfrac23 &amp; -\dfrac23 &amp; -\dfrac23
\end{vmatrix}\right|
=\frac16\cdot\frac{32}{27}=\frac{16}{81}
\end{aligned}</span></p>
</div>

## 二、（15 分）

<div class="exam-body" v-pre>
<p>求极限 <span class="tex-math tex-display">I=\lim_{n\to\infty}\frac{\ln n}{\ln\left(1^{2020}+2^{2020}+\cdots+n^{2020}\right)}</span></p>
<p><strong>【解答】</strong> 改写极限式，有 <span class="tex-math tex-display">I=\lim_{n\to\infty}\frac{\ln n}{2021\ln n+\ln\dfrac{1^{2020}+\cdots+n^{2020}}{n^{2021}}}</span></p>
<p><strong>【思路一】</strong>由定积分定义，得 <span class="tex-math tex-display">\begin{aligned}
&amp;\lim_{n\to\infty}\frac{1}{n^{2021}}\left(1^{2020}+2^{2020}+\cdots+n^{2020}\right)\\
={}&amp;\lim_{n\to\infty}\frac1n\left[\left(\frac1n\right)^{2020}+\left(\frac2n\right)^{2020}+\cdots+\left(\frac nn\right)^{2020}\right]\\
={}&amp;\int_0^1 x^{2020}\,\mathrm{d}x=\frac{1}{2021}
\end{aligned}</span> 代入极限式得 <span class="tex-math">I=\dfrac{1}{2021}</span>.</p>
<p><strong>【思路二】</strong>由 Stolz 公式，得 <span class="tex-math tex-display">\begin{aligned}
&amp;\lim_{n\to\infty}\frac{1}{n^{2021}}\left(1^{2020}+2^{2020}+\cdots+n^{2020}\right)\\
={}&amp;\lim_{n\to\infty}\frac{n^{2020}}{n^{2021}-(n-1)^{2021}}=\frac{1}{2021}
\end{aligned}</span> 故 <span class="tex-math">\ln\dfrac{1^{2020}+2^{2020}+\cdots+n^{2020}}{n^{2021}}</span> 有界. 故 <span class="tex-math">I=\dfrac{1}{2021}</span>.</p>
</div>

## 三、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A,B</span> 均为 2020 阶正交矩阵，齐次线性方程组 <span class="tex-math">Ax=Bx</span> <span class="tex-math">\left(x\in\mathbb{R}^{2020}\right)</span> 的解空间维数为 3. 问：矩阵 <span class="tex-math">A,B</span> 是否可能相似？证明你的结论.</p>
<p><strong>【解答】</strong> <span class="tex-math">A,B</span> 一定不相似. 证明如下：</p>
<p>令 <span class="tex-math">C=AB^{-1}</span>. 由于 <span class="tex-math">A,B</span> 均为正交矩阵，故 <span class="tex-math">C</span> 也是正交矩阵. <span class="tex-math">C</span> 视为复矩阵是酉矩阵，故可以复对角化. 即存在复可逆矩阵 <span class="tex-math">T</span> 和复对角矩阵 <span class="tex-math">D</span>，使得 <span class="tex-math">T^{-1}CT=D</span>，其中 <span class="tex-math">D</span> 的主对角线上的元素即为 <span class="tex-math">C</span> 的复特征值.</p>
<p>齐次线性方程组 <span class="tex-math">Ax=Bx</span> 的解空间维数为 3，则 <span class="tex-math">\operatorname{rank}(A-B)=2017</span>. 进而 <span class="tex-math tex-display">\begin{aligned}
\operatorname{rank}(D-I)&amp;=\operatorname{rank}\left(T^{-1}(C-I)T\right)\\
&amp;=\operatorname{rank}(C-I)=\operatorname{rank}\left((A-B)B^{-1}\right)\\
&amp;=\operatorname{rank}(A-B)=2017
\end{aligned}</span> 这表明对角矩阵 <span class="tex-math">D</span> 的主对角线上恰有 3 个元素是 1，即 <span class="tex-math">C</span> 有三重特征值 1. 由于正交矩阵的实特征值为 1 或 <span class="tex-math">-1</span>，而非实数特征值共轭成对出现，共有偶数个. 又 <span class="tex-math">C</span> 共有 2020 个特征值（计重数），故 <span class="tex-math">C</span> 有特征值 <span class="tex-math">-1</span>，且重数为奇数.</p>
<p><span class="tex-math">C</span> 的行列式是其所有特征值（计重数）之积. 注意到 <span class="tex-math">C</span> 的非实数特征值共轭成对出现，它们的乘积为正数，故 <span class="tex-math">\det C&lt;0</span>. 特别有 <span class="tex-math">\det\left(AB^{-1}\right)=\det C\neq1</span>. 即 <span class="tex-math">\det A\neq\det B</span>，所以 <span class="tex-math">A,B</span> 不相似.</p>
</div>

## 四、（20 分）

<div class="exam-body" v-pre>
<p>称非常值一元 <span class="tex-math">n</span> 次多项式（合并同类项后）的 <span class="tex-math">n-1</span> 次项（可能为 0）为第二项. 求所有 2020 次复系数首一多项式 <span class="tex-math">f(x)</span>，满足对 <span class="tex-math">f(x)</span> 的每个复根 <span class="tex-math">x_k</span>，都存在非常值复系数首一多项式 <span class="tex-math">g_k(x)</span> 和 <span class="tex-math">h_k(x)</span>，使得 <span class="tex-math">f(x)=(x-x_k)g_k(x)h_k(x)</span>，且 <span class="tex-math">g_k(x)</span> 和 <span class="tex-math">h_k(x)</span> 的第二项系数相等.</p>
<p><strong>【解答】</strong> 显然 <span class="tex-math">f(x)=x^{2020}</span> 满足题意. 以下证明这是唯一-解.</p>
<p>设 <span class="tex-math">f(x)</span> 的 2020 个复根为 <span class="tex-math">x_1,x_2,\cdots,x_{2020}</span>. 对每个 <span class="tex-math">k</span> <span class="tex-math">(1\le k\le 2020)</span>，由题设条件可设 <span class="tex-math">f(x)=(x-x_k)g_k(x)h_k(x)</span>，其中 <span class="tex-math">g_k(x),h_k(x)</span> 分别为 <span class="tex-math">m_k</span> 次和 <span class="tex-math">n_k</span> 次非常值首一多项式，第二项系数均为 <span class="tex-math">a_k</span>. 设 <span class="tex-math">g_k(x)</span> 的所有复根为 <span class="tex-math">y_{k,1},y_{k,2},\cdots,y_{k,m_k}</span>；<span class="tex-math">h_k(x)</span> 的所有复根为 <span class="tex-math">z_{k,1},z_{k,2},\cdots,z_{k,n_k}</span>. 这些根恰为所有 <span class="tex-math">x_j</span> <span class="tex-math">(j\neq k)</span>. 由韦达定理， <span class="tex-math tex-display">\begin{aligned}
a_k&amp;=(-1)^{m_k-1}\left(y_{k,1}+y_{k,2}+\cdots+y_{k,m_k}\right)\\
&amp;=(-1)^{n_k-1}\left(z_{k,1}+z_{k,2}+\cdots+z_{k,n_k}\right)
\end{aligned}</span> 对每个 <span class="tex-math">k</span>，将上式改写为 <span class="tex-math tex-display">\sum_{j\neq k}\varepsilon_{kj}x_j=0</span> 其中 <span class="tex-math">\varepsilon_{kj}=1</span> 或 <span class="tex-math">-1</span>.</p>
<p>这样，我们得到了关于 <span class="tex-math">x_1,x_2,\cdots,x_{2020}</span> 的齐次线性方程组，其系数矩阵 <span class="tex-math">A</span> 为 2020 阶方阵，主对角线上元素为 0. 主对角线外元素为 <span class="tex-math">1</span> 或 <span class="tex-math">-1</span>. 令 <span class="tex-math">B</span> 为 2020 阶方阵，其主对角线上元素为 0，主对角线外元素为 1，则容易计算出 <span class="tex-math">B</span> 的行列式为 <span class="tex-math">\det B=-2019</span>. 由行列式定义，<span class="tex-math">\det A</span> 与 <span class="tex-math">\det B</span> 的奇偶性相同，故 <span class="tex-math">\det A\neq0</span>.</p>
<p>从而上述齐次线性方程组只有零解，即 <span class="tex-math">x_1=x_2=\cdots=x_{2020}=0</span>. 这便证明了 <span class="tex-math">f(x)=x^{2020}</span>.</p>
<p><strong>【注】</strong>上面证明 <span class="tex-math">\det A\neq0</span> 也可以如下进行：显然 <span class="tex-math">\det A\equiv\det B\pmod 2</span>. 由于 <span class="tex-math tex-display">\det B=-2019\equiv1\pmod 2</span> 所以 <span class="tex-math">\det A\equiv1\pmod 2</span>，故 <span class="tex-math">\det A\neq0</span>.</p>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\varphi</span> 是 <span class="tex-math">\mathbb{R}</span> 上严格单调增加的连续函数，<span class="tex-math">\psi</span> 是 <span class="tex-math">\varphi</span> 的反函数，实数列 <span class="tex-math">\{x_n\}</span> 满足 <span class="tex-math tex-display">x_{n+2}=\psi\left(\left(1-\frac{1}{\sqrt n}\right)\varphi(x_n)+\frac{1}{\sqrt n}\varphi(x_{n+1})\right),\quad n\ge2.</span> 证明：<span class="tex-math">\{x_n\}</span> 收敛或举例说明 <span class="tex-math">\{x_n\}</span> 有可能发散.</p>
<p><strong>【解答】</strong> <span class="tex-math">\{x_n\}</span> 收敛. 证明如下：记 <span class="tex-math">y_n=\varphi(x_n)</span>，则 <span class="tex-math tex-display">y_{n+2}=\left(1-\frac{1}{\sqrt n}\right)y_n+\frac{1}{\sqrt n}y_{n+1},\quad n\ge2.</span> 令 <span class="tex-math">a_n=\min\{y_n,y_{n-1}\}</span>，<span class="tex-math">b_n=\max\{y_n,y_{n-1}\}</span>，<span class="tex-math">n\ge3</span>，则 <span class="tex-math tex-display">a_n\le y_{n+1}\le b_n,\quad n\ge3</span> 进而可得 <span class="tex-math">a_n\le a_{n+1}\le b_{n+1}\le b_n</span>，<span class="tex-math">n\ge3</span>. 所以 <span class="tex-math">\{a_n\},\{b_n\}</span> 均单调有界，从而收敛.</p>
<p>特别，<span class="tex-math">\{y_n\}</span> 有界. 由于 <span class="tex-math tex-display">y_{n+2}-y_{n+1}=-\left(1-\frac{1}{\sqrt n}\right)(y_{n+1}-y_n),\quad n\ge2</span> 因此可得 <span class="tex-math tex-display">|y_{n+2}-y_{n+1}|\le|y_3-y_2|\prod_{k=2}^{n}\left(1-\frac{1}{\sqrt k}\right),\quad n\ge2</span> 由于 <span class="tex-math">\displaystyle\prod_{k=2}^{\infty}\left(1-\frac{1}{\sqrt k}\right)</span> 趋于 0，故 <span class="tex-math">\displaystyle\lim_{n\to\infty}(y_{n+1}-y_n)=0</span>. 所以 <span class="tex-math tex-display">b_n-a_n=|y_n-y_{n-1}|\to0,\quad n\to\infty</span> 从而可知 <span class="tex-math">\{a_n\},\{b_n\}</span> 的极限相等，从而 <span class="tex-math">\{y_n\}</span> 收敛. 最后，由 <span class="tex-math">\psi</span> 的连续性可得 <span class="tex-math">\{x_n\}</span> 收敛.</p>
</div>

## 六、（20 分）

<div class="exam-body" v-pre>
<p>对于有界区间 <span class="tex-math">[a,b]</span> 的划分 <span class="tex-math tex-display">P:a=x_0&lt;x_1&lt;\cdots&lt;x_{n+1}=b</span> 其范数定义为 <span class="tex-math">\|P\|=\max\limits_{0\le k\le n}(x_{k+1}-x_k)</span>. 现设 <span class="tex-math">[a,b]</span> 上函数 <span class="tex-math">f</span> 满足 Lipschitz 条件，即存在常数 <span class="tex-math">M&gt;0</span>，使得对任何 <span class="tex-math">x,y\in[a,b]</span>，成立 <span class="tex-math">|f(x)-f(y)|\le M|x-y|</span>. 定义 <span class="tex-math tex-display">s(f;P)\equiv\sum_{k=0}^{n}\sqrt{|x_{k+1}-x_k|^2+|f(x_{k+1})-f(x_k)|^2}</span> 若 <span class="tex-math">\lim\limits_{\|P\|\to0^+}s(f;P)</span> 存在，则称曲线 <span class="tex-math">y=f(x)</span> 可求长. 记 <span class="tex-math">P_n</span> 为 <span class="tex-math">[a,b]</span> 的 <span class="tex-math">2^n</span> 等分. 证明：</p>
<p>(1) <span class="tex-math">\lim\limits_{n\to\infty}s(f;P_n)</span> 存在.(2) 曲线 <span class="tex-math">y=f(x)</span> 可求长.</p>
<p><strong>【解答】</strong> <strong>【思路一】</strong>由题设可知 <span class="tex-math tex-display">0\le s(f;P)\le\sum_{k=0}^{n}\sqrt{M^2+1}\,|x_{k+1}-x_k|=(b-a)\sqrt{M^2+1}</span> 因此，<span class="tex-math">s(f;P)</span> 有界.</p>
<p>(1) 由平面上点和点距离的三角不等式，可得 <span class="tex-math tex-display">s(f;P_n)\le s(f;P_{n+1}),\quad\forall n\ge1</span> 因此，<span class="tex-math">\{s(f;P_n)\}</span> 单调增加，结合有界性可知其收敛. 设极限为 <span class="tex-math">L</span>.</p>
<p>一般地，对于划分 <span class="tex-math">P,Q</span>，用 <span class="tex-math">P\oplus Q</span> 表示由 <span class="tex-math">P,Q</span> 的所有分点为分点的划分，则 <span class="tex-math tex-display">s(f;P\oplus Q)\ge s(f;P)</span></p>
<p>(2) 对于任何 <span class="tex-math">\varepsilon&gt;0</span>，有 <span class="tex-math">m\ge1</span> 使得 <span class="tex-math tex-display">s(f;P_m)\ge L-\varepsilon</span> 对于划分 <span class="tex-math">P</span>，用 <span class="tex-math">P\oplus P_m</span> 表示由 <span class="tex-math">P,P_m</span> 的所有分点为分点的划分，则 <span class="tex-math tex-display">s(f;P\oplus P_m)\ge s(f;P_m)\ge L-\varepsilon</span> 在 <span class="tex-math">s(f;P\oplus P_m)</span> 的和式中，与 <span class="tex-math">s(f;P)</span> 的和式中不同的项是涉及 <span class="tex-math">P_m</span> 的分点的项，总数不超过 <span class="tex-math">2^{m+1}</span> 项，相应的小区间长度不超过 <span class="tex-math">\|P\oplus P_m\|\le\|P\|</span>. 因此，这些项的和不超过 <span class="tex-math">2^{m+1}\sqrt{M^2+1}\,\|P\|</span>. 于是 <span class="tex-math tex-display">\begin{aligned}
s(f;P)&amp;\ge s(f;P\oplus P_m)-2^{m+1}\sqrt{M^2+1}\,\|P\|\\
&amp;\ge L-\varepsilon-2^{m+1}\sqrt{M^2+1}
\end{aligned}</span> 这样 <span class="tex-math">\varliminf\limits_{\|P\|\to0^+}s(f;P)\ge L-\varepsilon</span>，进而有 <span class="tex-math">\varliminf\limits_{\|P\|\to0^+}s(f;P)\ge L</span>.</p>
<p>类似地，记 <span class="tex-math">K=\varlimsup\limits_{\|P\|\to0^+}s(f;P)</span>. 对于任何 <span class="tex-math">\varepsilon&gt;0</span>，有划分 <span class="tex-math">Q</span> 使得 <span class="tex-math tex-display">s(f;Q)\ge K-\varepsilon</span> 则 <span class="tex-math">s(f;Q\oplus P_m)\ge s(f;Q)\ge K-\varepsilon</span>. 在 <span class="tex-math">s(f;Q\oplus P_m)</span> 的和式中，与 <span class="tex-math">s(f;P_m)</span> 的和式中不同的项是涉及 <span class="tex-math">Q</span> 的分点的项，总数不超过 <span class="tex-math">2N</span> 项，其中 <span class="tex-math">N</span> 是划分 <span class="tex-math">Q</span> 的分点数. 因此，这些项的和不超过 <span class="tex-math">2N\sqrt{M^2+1}\,\|P_m\|</span>. 于是 <span class="tex-math tex-display">\begin{aligned}
s(f;P_m)&amp;\ge s(f;Q\oplus P_m)-2N\sqrt{M^2+1}\,\|P_m\|\\
&amp;\ge K-\varepsilon-2N\sqrt{M^2+1}\,\|P_m\|
\end{aligned}</span> 这样，<span class="tex-math">L=\lim\limits_{m\to\infty}s(f;P_m)\ge K-\varepsilon</span>. 进而得 <span class="tex-math">L\ge K</span>. 结合 <span class="tex-math tex-display">K\ge\varliminf_{\|P\|\to0^+}s(f;P)\ge L</span> 得 <span class="tex-math">\lim\limits_{\|P\|\to0^+}s(f;P)=L</span>. 即 <span class="tex-math">y=f(x)</span> 可求长.</p>
<p><strong>【思路二】</strong>事实上，结合到 (1) 是 (2) 的推论，我们只需直接证明 (2). 证明过程如下：</p>
<p>由题设可知有 <span class="tex-math tex-display">0\le s(f;P)\le\sum_{k=0}^{n}\sqrt{M^2+1}\,|x_{k+1}-x_k|=(b-a)\sqrt{M^2+1}</span> 因此，<span class="tex-math">s(f;P)</span> 有界.</p>
<p>对于划分 <span class="tex-math">P,Q</span>，用 <span class="tex-math">P\oplus Q</span> 表示由 <span class="tex-math">P,Q</span> 的所有分点为分点的划分，由平面上点和点距离的三角不等式，立即有 <span class="tex-math tex-display">s(f;P\oplus Q)\ge s(f;P)</span> 考虑划分列 <span class="tex-math">\{Q_k\}</span> 使得 <span class="tex-math">\lim\limits_{k\to\infty}\|Q_k\|=0</span> 且 <span class="tex-math tex-display">\lim_{k\to\infty}s(f;Q_k)=L\equiv\varlimsup_{\|P\|\to0}s(f;P)</span> 对于每个 <span class="tex-math">k\ge1</span>，设 <span class="tex-math">N_k</span> 为划分 <span class="tex-math">Q_k</span> 的分点数. <span class="tex-math tex-display">s(f;P\oplus Q_k)\ge s(f;Q_k)\ge L-\varepsilon</span> 在 <span class="tex-math">s(f;P\oplus Q_k)</span> 的和式中，与 <span class="tex-math">s(f;P)</span> 的和式中不同的项是涉及 <span class="tex-math">Q_k</span> 的分点的项，总数不超过 <span class="tex-math">2N_k</span> 项，相应的小区间长度不超过 <span class="tex-math">\|P\oplus Q_k\|\le\|P\|</span>. 因此，这些项的和不超过 <span class="tex-math">2N_k\sqrt{M^2+1}\,\|P\|</span>. 于是 <span class="tex-math tex-display">\begin{aligned}
s(f;P)&amp;\ge s(f;P\oplus Q_k)-2N_k\sqrt{M^2+1}\,\|P\|\\
&amp;\ge s(f;Q_k)-2N_k\sqrt{M^2+1}\,\|P\|
\end{aligned}</span> 这样 <span class="tex-math">\varliminf\limits_{\|P\|\to0^+}s(f;P)\ge s(f,Q_k)</span>，<span class="tex-math">\forall k\ge1</span>，进而有 <span class="tex-math tex-display">\varliminf_{\|P\|\to0^+}s(f;P)\ge L=\varlimsup_{\|P\|\to0^+}s(f;P)</span> 所以 <span class="tex-math">\lim\limits_{\|P\|\to0^+}s(f;P)</span> 存在，即 <span class="tex-math">y=f(x)</span> 可求长. 自然也就有 <span class="tex-math">\lim\limits_{n\to\infty}s(f;P_n)</span> 存在.</p>
</div>
