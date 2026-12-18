---
title: "2022 年秋季学期计算物理（B）期末试卷（吴雨生班）（回忆版）及参考解答"
---

# 2022 年秋季学期计算物理（B）期末试卷（吴雨生班）（回忆版）及参考解答

<div class="exam-links">

阅读：[试题](/physics/computational-physics/2022-fall-final-wys) / [答案](/physics/computational-physics/2022-fall-final-wys-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/pdf/2022-fall-final-wys-with-answers.pdf) · [⬇️ 下载 PDF（139 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/computational-physics/pdf/2022-fall-final-wys-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/latex/2022-fall-final-wys/2022-fall-final-wys.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/2022-fall-final-wys-1.png) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/2022-fall-final-wys-2.jpg) · [🗂️ 原合集（第 7-11 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/computational-physics-b-final-collection-2021-2025.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">I=\displaystyle\int_{-\infty}^{\infty}\frac{1}{2}x^2e^{-|x|}\,dx</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>直接抽样法，抽 <span class="tex-math">e^{-|x|}</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">p(x)=\dfrac{1}{2}e^{-|x|}</span>，<span class="tex-math">-\infty&lt;x&lt;+\infty</span>，则原积分就是 <span class="tex-math tex-display">I=\int_{-\infty}^{+\infty}x^2p(x)\,dx=\mathbb{E}_p[X^2].</span> 直接抽样可先产生 <span class="tex-math">\xi_1,\xi_2\sim U(0,1)</span>，令 <span class="tex-math tex-display">R=-\ln\xi_1,\qquad X=\begin{cases}R, &amp; \xi_2&lt;1/2,\\ -R, &amp; \xi_2\ge 1/2.\end{cases}</span> 则 <span class="tex-math">X</span> 服从 <span class="tex-math">p(x)</span>。蒙特卡洛估计量为 <span class="tex-math">\hat{I}_N=\dfrac{1}{N}\sum_{k=1}^{N}X_k^2</span>。解析值为 <span class="tex-math tex-display">I=2\int_0^{\infty}\frac{1}{2}x^2e^{-x}\,dx=\int_0^{\infty}x^2e^{-x}\,dx=2.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>抽正态分布。</p>
<p><strong>【解答】</strong> 若取标准正态密度 <span class="tex-math">q(x)=\dfrac{1}{\sqrt{2\pi}}e^{-x^2/2}</span>，可用 Box–Muller 方法抽样： <span class="tex-math tex-display">X=\sqrt{-2\ln\xi_1}\cos(2\pi\xi_2)\sim N(0,1).</span> 对每个 <span class="tex-math">X_k</span> 计算权重 <span class="tex-math tex-display">w(X_k)=\frac{\frac{1}{2}X_k^2e^{-|X_k|}}{q(X_k)}=\frac{\sqrt{2\pi}}{2}X_k^2e^{X_k^2/2-|X_k|},</span> 重要抽样估计量为 <span class="tex-math tex-display">\hat{I}_N=\frac{1}{N}\sum_{k=1}^{N}\frac{\sqrt{2\pi}}{2}X_k^2e^{X_k^2/2-|X_k|},\qquad X_k\sim N(0,1).</span> 这种写法形式上无偏，但正态分布尾部比 <span class="tex-math">e^{-|x|}</span> 衰减更快，权重在大 <span class="tex-math">|x|</span> 处很大，方差很差，甚至会出现二阶矩发散的问题。因此本题直接按 <span class="tex-math">p(x)</span> 抽样更稳定。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">f(x,y)=6(x-y),\quad 0\le y\le x\le 1</span></p>
<p>用条件抽样法抽 <span class="tex-math">(x,y)</span>，画流程图或步骤。</p>
<p><span>（注：手写回忆版此处只写作“<span class="tex-math">f(x,y)=\cdots</span>”，具体形式据汇编版补全。）</span></p>
<p><strong>【解答】</strong> 对 <span class="tex-math">f(x,y)=6(x-y),\ 0\le y\le x\le 1</span>，先求边缘密度 <span class="tex-math tex-display">f_X(x)=\int_0^x 6(x-y)\,dy=3x^2,\qquad 0\le x\le 1,</span> 因而 <span class="tex-math">F_X(x)=\int_0^x 3t^2\,dt=x^3</span>。取 <span class="tex-math">\xi_1\sim U(0,1)</span>，令 <span class="tex-math">x=\xi_1^{1/3}</span>。条件密度为 <span class="tex-math tex-display">f_{Y|X}(y\mid x)=\frac{f(x,y)}{f_X(x)}=\frac{2(x-y)}{x^2},\qquad 0\le y\le x,</span> 其条件分布函数为 <span class="tex-math tex-display">F_{Y|X}(y\mid x)=\int_0^y\frac{2(x-t)}{x^2}\,dt=1-\Bigl(1-\frac{y}{x}\Bigr)^2.</span> 再取 <span class="tex-math">\xi_2\sim U(0,1)</span>，令 <span class="tex-math">\xi_2=1-(1-y/x)^2</span>，得 <span class="tex-math">y=x\bigl(1-\sqrt{1-\xi_2}\bigr)</span>。因此 <span class="tex-math tex-display">(x,y)=\Bigl(\xi_1^{1/3},\ \xi_1^{1/3}\bigl(1-\sqrt{1-\xi_2}\bigr)\Bigr)</span> 即为所需样本。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>伪代码写 Metropolis 流程。</p>
<p><strong>【解答】</strong> 使用对称试探分布 <span class="tex-math">T(x'\mid x)=T(x\mid x')</span> 时，Metropolis 抽样伪代码可写为：</p>
<pre><code>给定初始状态 x0，步长 delta，总步数 N
for i = 0,1,...,N-1:
    从对称试探分布 T(x&#39;|xi) 产生候选点 x&#39;
    计算接受率 A = min(1, pi(x&#39;)/pi(xi))
    产生 u ~ U(0,1)
    if u &lt; A:
        x_{i+1} = x&#39;
    else:
        x_{i+1} = x_i
丢弃热化段后，将保留的 x_i 作为目标分布 pi(x) 的样本</code></pre>
<p>关键点是接受率只含 <span class="tex-math">\pi(x')/\pi(x_i)</span>，所以归一化常数会相消。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">D:[0,1]\times[0,1]</span>分成 <span class="tex-math">16</span> 个格子 <span class="tex-math tex-display">\begin{cases}
\nabla^2\phi=0,\\
\phi|_{\partial D}=g(x,y)=xy,
\end{cases}
\qquad \text{求 }\phi_{11},\ \phi_{33}.</span> 其中 <span class="tex-math">x_i=i/4,\ y_j=j/4,\ \phi_{ij}\approx\phi(x_i,y_j)</span>。</p>
<p><span>（注：手写回忆版未写出 <span class="tex-math">g(x,y)</span> 的具体形式，且第二个下标字迹模糊；<span class="tex-math">g(x,y)=xy</span> 与 <span class="tex-math">\phi_{33}</span> 据汇编版补全。）</span></p>
<p><strong>【解答】</strong> 网格步长为 <span class="tex-math">h=\dfrac{1}{4},\ x_i=\dfrac{i}{4},\ y_j=\dfrac{j}{4}</span>。五点差分格式为 <span class="tex-math tex-display">\phi_{i+1,j}+\phi_{i-1,j}+\phi_{i,j+1}+\phi_{i,j-1}-4\phi_{ij}=0.</span> 因为边界函数为 <span class="tex-math">g(x,y)=xy</span>，而 <span class="tex-math">xy</span> 满足连续 Laplace 方程 <span class="tex-math">\nabla^2(xy)=0</span>，并且五点差分对双线性函数也给出零离散 Laplace 值，所以离散解由唯一性确定为 <span class="tex-math tex-display">\phi_{ij}=x_iy_j=\frac{ij}{16}.</span> 因此 <span class="tex-math">\phi_{11}=\dfrac{1}{16},\ \phi_{33}=\dfrac{9}{16}</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>分子动力学</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求某个分子受到多少个其它分子力。</p>
<p><span>（注：手写回忆版未给出具体数据。汇编版补全为：在周期性边界条件和最小像力约定下，二维正方形区域边长为 <span class="tex-math">L=10</span>，均匀划分为 <span class="tex-math">10\times 10</span> 个小格，每个小格中心有一个粒子，截断距离 <span class="tex-math">r_c=0.35L</span>，目标粒子为右下角粒子。）</span></p>
<p><strong>【解答】</strong> 正方形边长 <span class="tex-math">L=10</span>，划分为 <span class="tex-math">10\times 10</span> 个小格，格距 <span class="tex-math">a_0=L/10=1</span>。截断距离 <span class="tex-math">r_c=0.35L=3.5</span>。在周期性边界和最小像力约定下，以右下角粒子为目标，其他粒子相对于它的最小像位移可写为整数对 <span class="tex-math">(p,q)</span>，并满足 <span class="tex-math">p^2+q^2&lt;3.5^2=12.25,\ (p,q)\neq(0,0)</span>。逐项计数： <span class="tex-math tex-display">p=0:\ 6;\qquad p=\pm1:\ 14;\qquad p=\pm2:\ 10;\qquad p=\pm3:\ 6.</span> 因此相互作用粒子数为 <span class="tex-math">6+14+10+6=36</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>L-J 势解释：<span class="tex-math">r=\,?\,\sigma</span> 时力为 <span class="tex-math">0</span>，<span class="tex-math">r&lt;</span> 时排斥。</p>
<p><strong>【解答】</strong> Lennard–Jones 势通常写为 <span class="tex-math">U(r)=4\epsilon\bigl[(\sigma/r)^{12}-(\sigma/r)^{6}\bigr]</span>。其中 <span class="tex-math">\epsilon</span> 表示势阱深度，<span class="tex-math">\sigma</span> 是势能为零时的距离尺度。<span class="tex-math">r&lt;\sigma</span> 时排斥项占优，势能迅速升高；<span class="tex-math">r=\sigma</span> 时 <span class="tex-math">U=0</span>；势能在 <span class="tex-math">r=2^{1/6}\sigma</span> 处取最小值 <span class="tex-math">U_{\min}=-\epsilon</span>。当 <span class="tex-math">r&gt;2^{1/6}\sigma</span> 时主要表现为吸引，远距离时 <span class="tex-math">U(r)\to 0^-</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>L-J 势求 <span class="tex-math">\vec{F}_i</span>。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">\mathbf{r}_{ij}=\mathbf{r}_i-\mathbf{r}_j,\ r_{ij}=|\mathbf{r}_{ij}|</span>。粒子 <span class="tex-math">j</span> 对粒子 <span class="tex-math">i</span> 的力为 <span class="tex-math tex-display">\mathbf{F}_{ij}=-\nabla_{\mathbf{r}_i}U(r_{ij})=24\epsilon\Bigl[\frac{2\sigma^{12}}{r_{ij}^{14}}-\frac{\sigma^{6}}{r_{ij}^{8}}\Bigr]\mathbf{r}_{ij}.</span> 因而粒子 <span class="tex-math">i</span> 所受总力为 <span class="tex-math">\mathbf{F}_i=\sum_{j\neq i}\mathbf{F}_{ij}</span>，实际分子动力学计算中只对截断半径内的最小像粒子求和。</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>mma 求解基态能量，试探波函数 <span class="tex-math">\psi_0=f_0(r)</span>，<span class="tex-math">\psi_1=f_1(r)</span>。</p>
<p><span>（注：手写回忆版未写出具体函数。汇编版补全为：三维球对称量子体系，采用自然单位 <span class="tex-math">\hbar=1</span>，哈密顿量 <span class="tex-math">\hat{H}=-\dfrac{\nabla^2}{2\mu}+ar^3</span>，两个 <span class="tex-math">s</span> 态试探基函数 <span class="tex-math tex-display">\psi_0(r,\lambda)=\frac{\lambda^{3/2}}{\sqrt{\pi}}e^{-\lambda r},\qquad
\psi_1(r,\lambda)=\frac{\lambda^{3/2}}{\sqrt{3\pi}}(3-2\lambda r)e^{-\lambda r},</span> 球对称内积 <span class="tex-math">\langle f|g\rangle=4\pi\int_0^{\infty}r^2f(r)g(r)\,dr</span>；用 <span class="tex-math">\{\psi_0,\psi_1\}</span> 张成二维变分子空间，对哈密顿量矩阵较低本征值关于 <span class="tex-math">\lambda</span> 取极小，给出基态能量的变分上界。）</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>量纲分析。</p>
<p><strong>【解答】</strong> 采用自然单位 <span class="tex-math">\hbar=1</span>。指数 <span class="tex-math">\lambda r</span> 必须无量纲，所以 <span class="tex-math">[\lambda]=L^{-1}</span>。由动能项 <span class="tex-math">-\nabla^2/(2\mu)</span> 具有能量量纲，且 <span class="tex-math">\nabla^2\sim L^{-2}</span>，在自然单位下有 <span class="tex-math tex-display">[\mu]=E,\qquad [r]=E^{-1},\qquad [\lambda]=E.</span> 势能项 <span class="tex-math">ar^3</span> 也具有能量量纲，因此 <span class="tex-math">[a]E^{-3}=E</span>，即 <span class="tex-math">[a]=E^4</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>mma 代码证明 <span class="tex-math">\langle\psi_0|\psi_1\rangle=0</span>，正交归一。</p>
<p><strong>【解答】</strong> 球对称内积为 <span class="tex-math">\langle\psi_i|\psi_j\rangle=4\pi\int_0^{\infty}r^2\psi_i(r)\psi_j(r)\,dr</span>。Mathematica 代码：</p>
<pre><code>Clear[r, lambda]
$Assumptions = lambda &gt; 0 &amp;&amp; r &gt;= 0;
psi0[r_] := lambda^(3/2)/Sqrt[Pi] Exp[-lambda r];
psi1[r_] := lambda^(3/2)/Sqrt[3 Pi] (3 - 2 lambda r) Exp[-lambda r];
ip[f_, g_] := FullSimplify[Integrate[4 Pi r^2 f[r] g[r], {r, 0, Infinity}]]
ip[psi0, psi0]; ip[psi1, psi1]; ip[psi0, psi1]</code></pre>
<p>输出应为 <span class="tex-math">1,1,0</span>，即两个基函数正交归一。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">H</span> 矩阵及基态能量（用 mma 代码）。</p>
<p><strong>【解答】</strong> 对球对称函数，<span class="tex-math">\nabla^2\psi=\dfrac{1}{r^2}\dfrac{d}{dr}\Bigl(r^2\dfrac{d\psi}{dr}\Bigr)</span>。令 <span class="tex-math tex-display">H_{ij}=4\pi\int_0^{\infty}r^2\psi_i(r)\hat{H}\psi_j(r)\,dr,</span> 可得 <span class="tex-math tex-display">H=\begin{pmatrix}
\dfrac{\lambda^2}{2\mu}+\dfrac{15a}{2\lambda^3} &amp; \sqrt{3}\Bigl(\dfrac{\lambda^2}{3\mu}-\dfrac{15a}{2\lambda^3}\Bigr)\\[3ex]
\sqrt{3}\Bigl(\dfrac{\lambda^2}{3\mu}-\dfrac{15a}{2\lambda^3}\Bigr) &amp; \dfrac{7\lambda^2}{6\mu}+\dfrac{75a}{2\lambda^3}
\end{pmatrix}.</span> 用 <code>Eigenvalues[H]</code> 与 <code>NMinimize[{Min[evals],lambda&gt;0},lambda]</code> 即可得到基态能量的变分上界 <span class="tex-math tex-display">E_0^{\mathrm{var}}=\min_{\lambda&gt;0}\lambda_{\min}\bigl(H(\lambda)\bigr).</span></p>
</dd>
</dl>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>机器学习</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>判断。<span>（注：具体题目原卷信息缺失，从略。）</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>ROC 解释。</p>
<p><strong>【解答】</strong> ROC 曲线描述分类阈值改变时真正率和假正率之间的关系： <span class="tex-math tex-display">\mathrm{TPR}=\frac{\mathrm{TP}}{\mathrm{TP}+\mathrm{FN}},\qquad \mathrm{FPR}=\frac{\mathrm{FP}}{\mathrm{FP}+\mathrm{TN}}.</span> 阈值从严格到宽松变化时，可得到一条 <span class="tex-math">(\mathrm{FPR},\mathrm{TPR})</span> 曲线。AUC 是 ROC 曲线下的面积，可理解为随机抽取一个正样本和一个负样本时，分类器把正样本排在负样本前面的概率。AUC 越接近 1，排序能力越强；AUC 约为 0.5 时接近随机猜测。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>画决策树，划分数据集。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">x_1</span></th>
<th style="text-align: center;"><span class="tex-math">x_2</span></th>
<th style="text-align: center;"><span class="tex-math">y</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
</tr>
</tbody>
</table>
</div>
<p><span>（注：手写回忆版未记录训练数据，上表据汇编版补全。）</span></p>
<p><strong>【解答】</strong> 对给定数据，标签 <span class="tex-math">y=1</span> 当且仅当 <span class="tex-math">x_1=1,x_2=1</span>，因此可得到如下决策树： <span class="tex-math tex-display">\begin{array}{ll}
x_1=0? &amp; \text{是}\to y=0\\
 &amp; \text{否}\to\text{再看 }x_2\text{：}x_2=0\to y=0\text{，}x_2=1\to y=1
\end{array}</span> 划分解释为：先按 <span class="tex-math">x_1</span> 划分，<span class="tex-math">x_1=0</span> 的两个样本均为 <span class="tex-math">y=0</span>，已经是纯节点；<span class="tex-math">x_1=1</span> 的两个样本再按 <span class="tex-math">x_2</span> 划分，<span class="tex-math">x_2=0</span> 得到 <span class="tex-math">y=0</span>，<span class="tex-math">x_2=1</span> 得到 <span class="tex-math">y=1</span>。等价地，也可以先按 <span class="tex-math">x_2</span> 划分，结果对称。</p>
</dd>
</dl>
</dd>
</dl>
</div>
