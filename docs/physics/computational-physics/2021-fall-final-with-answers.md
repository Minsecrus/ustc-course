---
title: "2021 年秋季学期计算物理（B）期末试卷（回忆版）及参考解答"
---

# 2021 年秋季学期计算物理（B）期末试卷（回忆版）及参考解答

<div class="exam-links">

阅读：[试题](/physics/computational-physics/2021-fall-final) / [答案](/physics/computational-physics/2021-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/pdf/2021-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（123 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/computational-physics/pdf/2021-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/latex/2021-fall-final/2021-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/2021-fall-final.pdf) · [🗂️ 原合集（第 3-7 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/computational-physics-b-final-collection-2021-2025.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p><strong>蒙特卡洛方法</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>给定 Gamma 分布 <span class="tex-math tex-display">f(x)=\frac{\lambda^n}{\Gamma(n)}x^{n-1}e^{-\lambda x},\qquad x\ge 0,\ n\in\mathbb{N}^+,\ \lambda&gt;0,</span> 用变换法对其进行抽样并证明。<span>（注：原回忆：和作业题差不多，但是要自己写出抽样。）</span></p>
<p><strong>【解答】</strong> 当形状参数 <span class="tex-math">n</span> 为正整数时，Gamma 分布可看作 <span class="tex-math">n</span> 个独立同分布指数随机变量之和。设 <span class="tex-math">\xi_1,\dots,\xi_n\sim U(0,1)</span> 相互独立，并令 <span class="tex-math tex-display">X_i=-\frac{1}{\lambda}\ln\xi_i,\qquad X=\sum_{i=1}^{n}X_i=-\frac{1}{\lambda}\ln\Bigl(\prod_{i=1}^{n}\xi_i\Bigr).</span> 由反函数抽样可知每个 <span class="tex-math">X_i</span> 服从指数分布 <span class="tex-math">f_1(x)=\lambda e^{-\lambda x}\ (x\ge 0)</span>。<span class="tex-math">X</span> 的矩母函数为 <span class="tex-math tex-display">M_X(t)=\prod_{i=1}^{n}\mathbb{E}\bigl(e^{tX_i}\bigr)=\Bigl(\frac{\lambda}{\lambda-t}\Bigr)^{n},\qquad t&lt;\lambda,</span> 这正是 Gamma 分布 <span class="tex-math">f(x)=\dfrac{\lambda^n}{\Gamma(n)}x^{n-1}e^{-\lambda x}</span> 的矩母函数，因此上述变换得到目标分布。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>给定二维随机变量的联合概率密度 <span class="tex-math">f(x,y)</span>，写出利用边缘分布与条件分布进行抽样的步骤。</p>
<p><strong>【解答】</strong> 对二维密度 <span class="tex-math">f(x,y)</span>，先求边缘密度 <span class="tex-math">f_X(x)=\int f(x,y)\,dy</span> 及边缘分布函数 <span class="tex-math">F_X(x)=\int_{-\infty}^{x}f_X(t)\,dt</span>。产生 <span class="tex-math">\xi_1\sim U(0,1)</span>，令 <span class="tex-math">x=F_X^{-1}(\xi_1)</span>。再由条件密度 <span class="tex-math tex-display">f_{Y|X}(y\mid x)=\frac{f(x,y)}{f_X(x)}</span> 求条件分布函数 <span class="tex-math">F_{Y|X}(y\mid x)=\int_{-\infty}^{y}f_{Y|X}(s\mid x)\,ds</span>。产生 <span class="tex-math">\xi_2\sim U(0,1)</span>，令 <span class="tex-math">y=F_{Y|X}^{-1}(\xi_2\mid x)</span>，则 <span class="tex-math">(x,y)</span> 服从给定二维联合密度。若反函数不易显式写出，可在边缘抽样或条件抽样步骤中使用舍选法或数值反演。</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p><strong>蒙特卡洛方法</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>给定积分 <span class="tex-math">I=\int_D g(x)\,dx</span> 以及两个不同的分布密度函数 <span class="tex-math">p_1(x),p_2(x)</span>。设对 <span class="tex-math">k=1,2</span>，<span class="tex-math">p_k(x)&gt;0</span> 覆盖 <span class="tex-math">g(x)</span> 的非零区域，<span class="tex-math">\int_D p_k(x)\,dx=1</span>。用重要抽样法写出两种情况下的蒙特卡洛估计量、方差并比较，写出步骤。</p>
<p><strong>【解答】</strong> 对 <span class="tex-math">k=1,2</span>，把积分写成 <span class="tex-math tex-display">I=\int_D\frac{g(x)}{p_k(x)}p_k(x)\,dx=\mathbb{E}_{p_k}\Bigl[\frac{g(X)}{p_k(X)}\Bigr].</span> 从 <span class="tex-math">p_k</span> 抽取独立样本 <span class="tex-math">X_1^{(k)},\dots,X_N^{(k)}</span>，重要抽样估计量为 <span class="tex-math tex-display">\hat{I}_k=\frac{1}{N}\sum_{i=1}^{N}\frac{g\bigl(X_i^{(k)}\bigr)}{p_k\bigl(X_i^{(k)}\bigr)}.</span> 它是无偏估计，因为 <span class="tex-math">\mathbb{E}(\hat{I}_k)=I</span>。方差为 <span class="tex-math tex-display">\operatorname{Var}(\hat{I}_k)=\frac{1}{N}\Bigl[\int_D\frac{g(x)^2}{p_k(x)}\,dx-I^2\Bigr].</span> 哪个积分 <span class="tex-math">\int g^2/p_k</span> 更小，哪个重要抽样方案的方差就更小。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>解释方差不一样的原因。</p>
<p><strong>【解答】</strong> 方差不同的原因是权重 <span class="tex-math">w_k(x)=g(x)/p_k(x)</span> 的波动不同。若 <span class="tex-math">p_k</span> 在 <span class="tex-math">|g|</span> 大的区域取值太小，则少数样本会产生很大的权重，导致方差增大；若 <span class="tex-math">p_k</span> 与 <span class="tex-math">|g|</span> 的形状接近，权重更平稳，方差较小。若 <span class="tex-math">g(x)\ge 0</span>，理论最优选择为 <span class="tex-math tex-display">p^{*}(x)=\frac{g(x)}{\int_D g(x)\,dx},</span> 此时 <span class="tex-math">g(x)/p^{*}(x)</span> 为常数，方差为 0。</p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p><strong>有限差分法</strong></p>
<p>用五点差分格式解 Laplace 方程 <span class="tex-math">\nabla^2u=0</span>，计算三个内点的函数值。取网格 <span class="tex-math tex-display">x=0,2,4,6,8,\qquad y=0,2,4,</span> 边界条件为 <span class="tex-math tex-display">u(0,y)=u(x,0)=u(x,4)=0,\qquad u(8,y)=\sin\frac{\pi y}{4}.</span> 求 <span class="tex-math">(2,2),(4,2),(6,2)</span> 三个内点处的函数值。</p>
<p><span>（注：原回忆版仅记“五点差分格式解 Laplace 方程，计算三个点”，上述网格与边界数据为汇编版补全。）</span></p>
<p><strong>【解答】</strong> 三个内点记为 <span class="tex-math">u_1=u(2,2),\ u_2=u(4,2),\ u_3=u(6,2)</span>。因为 <span class="tex-math">\Delta x=\Delta y=2</span>，五点差分格式为 <span class="tex-math tex-display">u_{i+1,j}+u_{i-1,j}+u_{i,j+1}+u_{i,j-1}-4u_{i,j}=0.</span> 边界上有 <span class="tex-math">u(0,y)=u(x,0)=u(x,4)=0</span>，<span class="tex-math">u(8,2)=\sin\frac{\pi}{2}=1</span>。于是 <span class="tex-math tex-display">-4u_1+u_2=0,\qquad u_1-4u_2+u_3=0,\qquad u_2-4u_3+1=0,</span> 即 <span class="tex-math tex-display">4u_1-u_2=0,\qquad -u_1+4u_2-u_3=0,\qquad -u_2+4u_3=1.</span> 解得 <span class="tex-math tex-display">u(2,2)=\frac{1}{56},\qquad u(4,2)=\frac{1}{14},\qquad u(6,2)=\frac{15}{56}.</span></p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p><strong>蒙特卡洛方法</strong></p>
<p>写出减除法进行蒙特卡洛抽样的步骤。设目标密度可写为 <span class="tex-math tex-display">p(x)=\frac{g(x)-h(x)}{C},\qquad 0\le h(x)\le g(x),\qquad C=\int\bigl[g(x)-h(x)\bigr]dx,</span> 并且容易从 <span class="tex-math">q(x)=g(x)/G,\ G=\int g(x)\,dx</span> 抽样。</p>
<p><strong>【解答】</strong> 减除法可看成用 <span class="tex-math">g(x)</span> 对 <span class="tex-math">g(x)-h(x)</span> 作舍选抽样。步骤如下：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>从容易抽样的密度 <span class="tex-math">q(x)=\dfrac{g(x)}{G},\ G=\int g(x)\,dx</span> 产生候选样本 <span class="tex-math">X</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>产生 <span class="tex-math">u\sim U(0,1)</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>以概率 <span class="tex-math tex-display">A(X)=\frac{g(X)-h(X)}{g(X)}=1-\frac{h(X)}{g(X)}</span> 接受 <span class="tex-math">X</span>，否则拒绝并重新抽样。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>重复上述步骤，直到得到足够多的样本。</p>
</dd>
</dl>
<p>接受样本的密度正比于 <span class="tex-math tex-display">q(x)A(x)=\frac{g(x)}{G}\cdot\frac{g(x)-h(x)}{g(x)}=\frac{g(x)-h(x)}{G},</span> 归一化后就是 <span class="tex-math">p(x)=\dfrac{g(x)-h(x)}{C}</span>。因此减除法得到目标密度。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p><strong>分子动力学</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>用最小像力和周期性边界条件计算给定粒子受到多少个粒子的作用。设二维正方形周期区域边长 <span class="tex-math">L=10</span>，均匀划分为 <span class="tex-math">10\times 10</span> 个小格，每个小格中心放置一个粒子，目标粒子为右下角粒子，截断距离 <span class="tex-math">r_c=0.35L</span>。</p>
<p><span>（注：原回忆版未给出具体数据，上述数据为汇编版补全。）</span></p>
<p><strong>【解答】</strong> 正方形边长 <span class="tex-math">L=10</span>，划分为 <span class="tex-math">10\times 10</span> 个小格，格距为 1。截断半径 <span class="tex-math">r_c=0.35L=3.5</span>。在周期性边界和最小像力约定下，其他粒子相对右下角目标粒子的最小像位移可写成整数对 <span class="tex-math">(p,q)</span>，并满足 <span class="tex-math tex-display">p^2+q^2&lt;3.5^2=12.25,\qquad (p,q)\neq(0,0).</span> 逐项计数： <span class="tex-math tex-display">\begin{align*}
p=0&amp;:\ q=\pm1,\pm2,\pm3,\quad 6\text{ 个};\\
p=\pm1&amp;:\ q=0,\pm1,\pm2,\pm3,\quad 14\text{ 个};\\
p=\pm2&amp;:\ q=0,\pm1,\pm2,\quad 10\text{ 个};\\
p=\pm3&amp;:\ q=0,\pm1,\quad 6\text{ 个}.
\end{align*}</span> 因此目标粒子受到 <span class="tex-math">6+14+10+6=36</span> 个其他粒子的作用。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>写出 Lennard–Jones 势的表达式，说明 <span class="tex-math">\epsilon</span> 和 <span class="tex-math">\sigma</span> 的物理意义，并说明势能极小值的位置。</p>
<p><strong>【解答】</strong> Lennard–Jones 势为 <span class="tex-math tex-display">U(r)=4\epsilon\Bigl[\Bigl(\frac{\sigma}{r}\Bigr)^{12}-\Bigl(\frac{\sigma}{r}\Bigr)^{6}\Bigr].</span> 其中 <span class="tex-math">\epsilon</span> 表示势阱深度，<span class="tex-math">\sigma</span> 是势能过零点对应的长度尺度。<span class="tex-math">r&lt;\sigma</span> 时排斥项占主导，势能迅速升高；<span class="tex-math">r&gt;\sigma</span> 后吸引项起主要作用并逐渐趋于 <span class="tex-math">0^-</span>。由 <span class="tex-math">\dfrac{dU}{dr}=0</span> 得 <span class="tex-math tex-display">r_{\min}=2^{1/6}\sigma,\qquad U_{\min}=-\epsilon.</span> 粒子 <span class="tex-math">j</span> 对粒子 <span class="tex-math">i</span> 的力可写为 <span class="tex-math tex-display">\mathbf{F}_{ij}=24\epsilon\Bigl[\frac{2\sigma^{12}}{r_{ij}^{14}}-\frac{\sigma^{6}}{r_{ij}^{8}}\Bigr]\mathbf{r}_{ij},\qquad \mathbf{r}_{ij}=\mathbf{r}_i-\mathbf{r}_j.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>给定 <span class="tex-math">r^n</span> 和 <span class="tex-math">v^n</span>，写出用 Verlet 算法计算 <span class="tex-math">r^{n+1}</span> 和 <span class="tex-math">v^{n+1}</span> 的步骤。</p>
<p><strong>【解答】</strong> 速度 Verlet 格式为：先由当前坐标计算力和加速度 <span class="tex-math">\mathbf{a}_n=\mathbf{F}(\mathbf{r}_n)/m</span>。位置更新为 <span class="tex-math tex-display">\mathbf{r}_{n+1}=\mathbf{r}_n+\mathbf{v}_n\Delta t+\tfrac{1}{2}\mathbf{a}_n\Delta t^2.</span> 再由新位置计算 <span class="tex-math">\mathbf{a}_{n+1}=\mathbf{F}(\mathbf{r}_{n+1})/m</span>。最后更新速度 <span class="tex-math tex-display">\mathbf{v}_{n+1}=\mathbf{v}_n+\tfrac{1}{2}(\mathbf{a}_n+\mathbf{a}_{n+1})\Delta t.</span> 若使用位置 Verlet，则位置递推也可写为 <span class="tex-math">\mathbf{r}_{n+1}=2\mathbf{r}_n-\mathbf{r}_{n-1}+\mathbf{a}_n\Delta t^2</span>。</p>
</dd>
</dl>
</dd>
<dt><span>六、</span></dt>
<dd>
<p><strong>变分法与 Mathematica</strong></p>
<p>用 Mathematica 解球坐标系下的量子力学变分问题。设 <span class="tex-math tex-display">\hat{H}=-\frac{\nabla^2}{2\mu}+ar^3,\qquad
\Psi_0(r,\lambda)=\frac{\lambda^{3/2}}{\sqrt{\pi}}e^{-\lambda r},\qquad
\Psi_1(r,\lambda)=\frac{\lambda^{3/2}}{\sqrt{3\pi}}(3-2\lambda r)e^{-\lambda r}.</span> <span>（注：原回忆版只记“题目给定了试探波函数”，上述具体形式为汇编版补全。）</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>采用自然单位制，分析题目中三个参数的量纲（表示为能量量纲 <span class="tex-math">\dim[E]</span> 的幂次）。</p>
<p><strong>【解答】</strong> 采用自然单位 <span class="tex-math">\hbar=1</span>。指数 <span class="tex-math">\lambda r</span> 必须无量纲，因此 <span class="tex-math tex-display">[r]=E^{-1},\qquad [\lambda]=E.</span> 动能项 <span class="tex-math">-\nabla^2/(2\mu)</span> 具有能量量纲，而 <span class="tex-math">\nabla^2\sim E^2</span>，所以 <span class="tex-math">[\mu]=E</span>。势能项 <span class="tex-math">ar^3</span> 也具有能量量纲，因此 <span class="tex-math">[a]E^{-3}=E</span>，即 <span class="tex-math">[a]=E^4</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>根据要求用 Mathematica 代码定义 <span class="tex-math">\Psi_0,\Psi_1</span> 及哈密顿量。</p>
<p><strong>【解答】</strong> Mathematica 中可按如下方式定义波函数、内积和哈密顿量：</p>
<pre><code>Clear[r, lambda, mu, a]
$Assumptions = lambda &gt; 0 &amp;&amp; mu &gt; 0 &amp;&amp; a &gt; 0 &amp;&amp; r &gt;= 0;
psi0[r_] := lambda^(3/2)/Sqrt[Pi] Exp[-lambda r];
psi1[r_] := lambda^(3/2)/Sqrt[3 Pi] (3 - 2 lambda r) Exp[-lambda r];
ip[f_, g_] := FullSimplify[Integrate[4 Pi r^2 f[r] g[r], {r, 0, Infinity}]]
lap[f_] := 1/r^2 D[r^2 D[f, r], r];
ham[f_] := -lap[f]/(2 mu) + a r^3 f;</code></pre>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>证明两个 <span class="tex-math">s</span> 态波函数的正交性与归一性。</p>
<p><strong>【解答】</strong> 正交归一性由球对称内积 <span class="tex-math tex-display">\langle f|g\rangle=4\pi\int_0^{\infty}r^2f(r)g(r)\,dr</span> 给出。计算得 <span class="tex-math tex-display">\langle\psi_0|\psi_0\rangle=1,\qquad \langle\psi_1|\psi_1\rangle=1,\qquad \langle\psi_0|\psi_1\rangle=0.</span> Mathematica 代码为 <code>ip[psi0,psi0]</code>，<code>ip[psi1,psi1]</code>，<code>ip[psi0,psi1]</code>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>用 Mathematica 表示哈密顿量矩阵，然后用变分法求基态能量。<span>（注：据原回忆，题目给定了矩阵相关的函数。）</span></p>
<p><strong>【解答】</strong> 哈密顿量矩阵元为 <span class="tex-math tex-display">H_{ij}=4\pi\int_0^{\infty}r^2\psi_i(r)\hat{H}\psi_j(r)\,dr.</span> 对 <span class="tex-math">\{\psi_0,\psi_1\}</span> 得 <span class="tex-math tex-display">H=\begin{pmatrix}
\dfrac{\lambda^2}{2\mu}+\dfrac{15a}{2\lambda^3} &amp; \sqrt{3}\Bigl(\dfrac{\lambda^2}{3\mu}-\dfrac{15a}{2\lambda^3}\Bigr)\\[3ex]
\sqrt{3}\Bigl(\dfrac{\lambda^2}{3\mu}-\dfrac{15a}{2\lambda^3}\Bigr) &amp; \dfrac{7\lambda^2}{6\mu}+\dfrac{75a}{2\lambda^3}
\end{pmatrix}.</span> 基态能量的二维变分上界为 <span class="tex-math tex-display">E_0^{\mathrm{var}}=\min_{\lambda&gt;0}\lambda_{\min}\bigl(H(\lambda)\bigr),</span> 其中 <span class="tex-math">\lambda_{\min}(H(\lambda))</span> 表示矩阵的较低本征值。Mathematica 中可用 <code>Eigenvalues[H]</code> 与 <code>NMinimize</code> 实现。</p>
</dd>
</dl>
</dd>
<dt><span>七、</span></dt>
<dd>
<p><strong>机器学习（随机森林）</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>几道判断题。</p>
</dd>
</dl>
<p><span>（注：第 (2)、(3) 小题原回忆版未记录具体题目内容。）</span></p>
</dd>
</dl>
</div>
