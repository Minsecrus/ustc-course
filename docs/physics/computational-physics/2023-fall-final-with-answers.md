---
title: "2023 年秋季学期计算物理（B）期末试卷（吴雨生班）（回忆版）及参考解答"
---

# 2023 年秋季学期计算物理（B）期末试卷（吴雨生班）（回忆版）及参考解答

<div class="exam-links">

阅读：[试题](/physics/computational-physics/2023-fall-final) / [答案](/physics/computational-physics/2023-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/pdf/2023-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（157 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/computational-physics/pdf/2023-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/latex/2023-fall-final/2023-fall-final.tex) · [🗂️ 原合集（第 15-21 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/computational-physics-b-final-collection-2021-2025.pdf)

</div>

### 题 1. 蒙特卡洛方法

<div class="exam-body" v-pre>
<p>考虑在高能物理中描述不稳定粒子的不变质量谱的 Breit–Wigner 分布 <span class="tex-math tex-display">f(x)=\frac{k}{(x^2-m^2)^2+m^2\Gamma^2},\qquad x\in[m,+\infty),</span> 其中 <span class="tex-math">k</span> 为归一化常数。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>使用第一类舍选法对 <span class="tex-math">f(x)</span> 抽样，给出抽样效率并探讨如何优化抽样范围。</p>
<p><strong>【解答】</strong> 第一类舍选法若直接在 <span class="tex-math">[m,\infty)</span> 上取均匀试探，矩形面积无穷大，接受率为 <span class="tex-math">0</span>，因此实际必须先截断到 <span class="tex-math">[m,b]</span>。在该区间内有 <span class="tex-math tex-display">f_{\max}=f(m)=\frac{k}{m^2\Gamma^2}.</span> 可令 <span class="tex-math">x=m+(b-m)\xi_1,\ y=f_{\max}\xi_2</span>，若 <span class="tex-math">y\le f(x)</span> 则接受 <span class="tex-math">x</span>，否则重抽。若目标仍按原来的归一化 <span class="tex-math">f</span> 计算，则接受率为 <span class="tex-math tex-display">\eta_1(b)=\frac{\int_m^b f(x)\,dx}{(b-m)f_{\max}}=\frac{m^2\Gamma^2}{k(b-m)}\int_m^b f(x)\,dx.</span> 取 <span class="tex-math">b</span> 越大，尾部遗漏越小，但矩形面积增大、效率下降；通常令尾概率 <span class="tex-math">\int_b^\infty f(x)\,dx&lt;\varepsilon</span> 后选择尽可能小的 <span class="tex-math">b</span>，或把峰附近和尾部分段抽样。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>使用第二类舍选法对 <span class="tex-math">f(x)</span> 抽样，<span class="tex-math">h(x)=\dfrac{m}{x^2}</span>，给出抽样效率并探讨与 (1) 的区别。</p>
<p><strong>【解答】</strong> 第二类舍选法取归一化比较函数 <span class="tex-math tex-display">h(x)=\frac{m}{x^2},\qquad x\in[m,\infty),\qquad \int_m^\infty h(x)\,dx=1.</span> 其分布函数为 <span class="tex-math">H(x)=1-m/x</span>，故可由 <span class="tex-math">x=\dfrac{m}{1-\xi_1}</span> 抽取 <span class="tex-math">h(x)</span> 的样本。令 <span class="tex-math tex-display">M=\max_{x\ge m}\frac{f(x)}{h(x)}=\frac{k}{m}\max_{x\ge m}\frac{x^2}{(x^2-m^2)^2+m^2\Gamma^2}.</span> 极值点满足 <span class="tex-math">x_*^2=m\sqrt{m^2+\Gamma^2}</span>，因而 <span class="tex-math tex-display">M=\frac{k\bigl(\sqrt{m^2+\Gamma^2}+m\bigr)}{2m^2\Gamma^2}.</span> 用 <span class="tex-math">\xi_2</span> 判断 <span class="tex-math">\xi_2\le\dfrac{f(x)}{Mh(x)}</span> 时接受。由于 <span class="tex-math">h</span> 已归一化，抽样效率为 <span class="tex-math">\eta_2=1/M</span>。与第一类舍选法相比，第二类舍选法不需要人为截断无穷区间，比较函数还能覆盖长尾；缺点是需要构造合适的 <span class="tex-math">h(x)</span> 并求出上界 <span class="tex-math">M</span>。</p>
</dd>
</dl>
</div>

### 题 2. 蒙特卡洛方法

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对 <span class="tex-math">f(x)=n(1-e^{-x})^{n-1}e^{-x},\ n\in\mathbb{N}^+,\ x\in[0,\infty)</span>，证明 <span class="tex-math">x</span> 的抽样方法为 <span class="tex-math tex-display">x=\max\{-\ln\xi_1,-\ln\xi_2,\dots,-\ln\xi_n\},\qquad \xi_i\in[0,1].</span></p>
<p><strong>【解答】</strong> 令 <span class="tex-math">Y_i=-\ln\xi_i,\ i=1,\dots,n</span>。则 <span class="tex-math">Y_i</span> 服从参数为 <span class="tex-math">1</span> 的指数分布，<span class="tex-math">P(Y_i\le x)=1-e^{-x},\ x\ge0</span>。若 <span class="tex-math">X=\max(Y_1,\dots,Y_n)</span>，则 <span class="tex-math tex-display">P(X\le x)=\prod_{i=1}^n P(Y_i\le x)=(1-e^{-x})^n.</span> 对 <span class="tex-math">x</span> 求导得到 <span class="tex-math">p_X(x)=n(1-e^{-x})^{n-1}e^{-x}</span>，即题设分布。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>利用 (1) 中结论，结合叠加原理，对满足如下分布密度函数的随机变量进行抽样，画出流程框图或写出抽样步骤： <span class="tex-math tex-display">f(x)=\frac32\bigl(e^{-x}-2e^{-2x}+e^{-3x}\bigr)+\frac{1}{\sqrt{2\pi}}e^{-x^2/2}.</span></p>
<p><strong>【解答】</strong> 在 <span class="tex-math">x\ge0</span> 上， <span class="tex-math tex-display">\frac32(e^{-x}-2e^{-2x}+e^{-3x})=\frac12\cdot3(1-e^{-x})^2e^{-x},</span> 而 <span class="tex-math">\displaystyle\int_0^\infty\frac{1}{\sqrt{2\pi}}e^{-x^2/2}dx=\frac12</span>。因此该分布可看成两个权重均为 <span class="tex-math">1/2</span> 的分布叠加：一半来自 <span class="tex-math">n=3</span> 的最大指数样本，一半来自半正态分布。抽样步骤为： <span class="tex-math tex-display">\xi_0\sim U(0,1).</span> 若 <span class="tex-math">\xi_0&lt;1/2</span>，产生 <span class="tex-math">\xi_1,\xi_2,\xi_3</span>，取 <span class="tex-math">x=\max\{-\ln\xi_1,-\ln\xi_2,-\ln\xi_3\}</span>。若 <span class="tex-math">\xi_0\ge1/2</span>，产生标准正态 <span class="tex-math">Z\sim N(0,1)</span>，取 <span class="tex-math">x=|Z|</span>。</p>
</dd>
</dl>
</div>

### 题 3. 蒙特卡洛方法

<div class="exam-body" v-pre>
<p>在 2D-Ising Model 中，<span class="tex-math">H(\vec s,\vec J)=-\dfrac12\sum_{i\ne j}J_{ij}s_is_j</span>。系统在温度 <span class="tex-math">T</span> 下为平衡态，系统态满足 Boltzmann 分布 <span class="tex-math">\sim\dfrac1Z e^{-H(\vec s,\vec J)/(k_BT)}</span>。写出用 Metropolis 方法完成系统态抽样的步骤，给出系统总磁矩的期望，探讨其与温度的依赖关系。</p>
<p><strong>【解答】</strong> Metropolis 抽样步骤如下：先给定初始自旋构型 <span class="tex-math">\vec s</span>，其中 <span class="tex-math">s_i=\pm1</span>，并设定温度 <span class="tex-math">T</span>。每一步随机选取一个格点 <span class="tex-math">i</span>，提出翻转 <span class="tex-math">s_i\to-s_i</span>。只需计算翻转前后的能量差 <span class="tex-math tex-display">\Delta H=H(\vec s')-H(\vec s)=2s_i\sum_j J_{ij}s_j.</span> 若 <span class="tex-math">\Delta H\le0</span>，接受翻转；若 <span class="tex-math">\Delta H&gt;0</span>，以概率 <span class="tex-math">\exp\Bigl(-\dfrac{\Delta H}{k_BT}\Bigr)</span> 接受，否则保持原状态。经过充分热化后，对构型进行采样统计。系统总磁矩可写为 <span class="tex-math">M(\vec s)=\sum_i s_i</span>，其平衡期望为 <span class="tex-math tex-display">\langle M\rangle=\frac1Z\sum_{\vec s}M(\vec s)\exp\Bigl[-\frac{H(\vec s,\vec J)}{k_BT}\Bigr].</span> 在零外场有限系统中，由于正负磁化态对称，常用 <span class="tex-math">\langle|M|\rangle/N</span> 作为序参量。铁磁耦合 <span class="tex-math">J_{ij}&gt;0</span> 时，低温下自旋趋于同向排列，<span class="tex-math">\langle|M|\rangle/N</span> 接近 <span class="tex-math">1</span>；高温下热涨落占主导，自旋近似随机，<span class="tex-math">\langle|M|\rangle/N</span> 接近 <span class="tex-math">0</span>。在临界温度附近磁矩快速变化，磁化率涨落通常出现峰值。</p>
</div>

### 题 4. 数值微分方程

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>推导二阶 Runge–Kutta 公式。</p>
<p><strong>【解答】</strong> 对常微分方程 <span class="tex-math">y'=f(t,y)</span>，设二阶 Runge–Kutta 格式为 <span class="tex-math">y_{n+1}=y_n+h(\alpha k_1+\beta k_2)</span>，其中 <span class="tex-math">k_1=f(t_n,y_n),\ k_2=f(t_n+ph,\ y_n+qhk_1)</span>。与 Taylor 展开匹配到二阶，需满足 <span class="tex-math tex-display">\alpha+\beta=1,\qquad \beta p=\frac12,\qquad \beta q=\frac12.</span> 取 <span class="tex-math">\alpha=0,\beta=1,p=q=1/2</span>，得到中点格式 <span class="tex-math tex-display">k_1=f(t_n,y_n),\quad k_2=f\Bigl(t_n+\frac h2,\ y_n+\frac h2k_1\Bigr),\quad y_{n+1}=y_n+hk_2.</span> 也可取 <span class="tex-math">\alpha=\beta=1/2,\ p=q=1</span>，得到 Heun 格式。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>用有限元法求解一类 Poisson 方程 <span class="tex-math tex-display">\nabla^2\phi=-\frac{\rho}{\epsilon},\qquad \phi|_L=\phi_0,</span> 其 <span class="tex-math">\delta I(\phi)=0</span> 的泛函为 <span class="tex-math tex-display">I(\phi)=\int_D\Bigl[\frac{\epsilon}{2}(\nabla\phi)^2-\rho\phi\Bigr]dS.</span></p>
<p><strong>【解答】</strong> 令近似解写为 <span class="tex-math">\phi_h(r)=\sum_j\phi_jN_j(r)</span>，其中 <span class="tex-math">N_j</span> 为有限元基函数，边界节点满足给定 Dirichlet 条件 <span class="tex-math">\phi|_L=\phi_0</span>。由 <span class="tex-math tex-display">I(\phi)=\int_D\Bigl[\frac{\epsilon}{2}|\nabla\phi|^2-\rho\phi\Bigr]dS</span> 作变分，得到弱形式 <span class="tex-math tex-display">\int_D\epsilon\nabla\phi\cdot\nabla v\,dS=\int_D\rho v\,dS.</span> 代入基函数后形成线性方程组 <span class="tex-math">K\phi=b</span>，其中 <span class="tex-math tex-display">K_{ij}=\int_D\epsilon\nabla N_i\cdot\nabla N_j\,dS,\qquad b_i=\int_D\rho N_i\,dS.</span> 实际计算时在每个单元上计算 <span class="tex-math">K^e,b^e</span>，组装到全局矩阵，施加边界条件后求解内部节点的 <span class="tex-math">\phi_j</span>。</p>
</dd>
</dl>
</div>

### 题 5. 分子动力学

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>将边长为 <span class="tex-math">L</span> 的正方形区域均匀划分为 100 格子，每格中央有一粒子，<span class="tex-math">r_c=0.35L</span>。使用周期性边界条件和最小像力约定，请问多少粒子与最右侧粒子有相互作用。</p>
<p><strong>【解答】</strong> 正方形被分成 <span class="tex-math">10\times10</span> 个格子，格距为 <span class="tex-math">a=L/10</span>。截断距离为 <span class="tex-math">r_c=0.35L=3.5a</span>。在周期性边界和最小像约定下，与任意一个粒子相互作用的其他粒子对应整数位移 <span class="tex-math">(p,q)</span>，满足 <span class="tex-math">p^2+q^2\le(3.5)^2,\ (p,q)\ne(0,0)</span>。因为 <span class="tex-math">p,q</span> 为整数，所以等价于 <span class="tex-math">p^2+q^2\le12</span>。逐项计数：<span class="tex-math">p=0:6;\ p=\pm1:14;\ p=\pm2:10;\ p=\pm3:6</span>。总数为 <span class="tex-math">6+14+10+6=36</span>。因此不计自身时，有 36 个粒子与最右侧粒子有相互作用。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>什么是对关联函数？写出 Lennard–Jones 势下对关联函数随距离变化的特征。</p>
<p><strong>【解答】</strong> 对关联函数 <span class="tex-math">g(r)</span> 描述在距离 <span class="tex-math">r</span> 处找到另一粒子的概率相对于理想均匀气体的增强或减弱。在二维体系中可写为 <span class="tex-math tex-display">g(r)=\frac{1}{\rho N}\Bigl\langle\sum_{i\ne j}\frac{\delta(r-r_{ij})}{2\pi r}\Bigr\rangle,\qquad \rho=N/L^2.</span> Lennard–Jones 势下，短距离因强排斥而 <span class="tex-math">g(r)\approx0</span>；在势能极小值附近 <span class="tex-math">r=2^{1/6}\sigma</span> 附近出现第一峰；液体中随后出现逐渐衰减的振荡峰，远距离 <span class="tex-math">g(r)\to1</span>。低温或固体相中峰更尖锐且延伸更远。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>写出求解 Verlet 速度形式的基本流程。</p>
<p><strong>【解答】</strong> 速度 Verlet 基本流程为：先给定 <span class="tex-math">r_i(t),v_i(t)</span>，由势能计算 <span class="tex-math">F_i(t)</span>；再更新位置 <span class="tex-math tex-display">r_i(t+\Delta t)=r_i(t)+v_i(t)\Delta t+\frac{F_i(t)}{2m_i}\Delta t^2.</span> 对新位置施加周期性边界条件，重新计算 <span class="tex-math">F_i(t+\Delta t)</span>，然后更新速度 <span class="tex-math tex-display">v_i(t+\Delta t)=v_i(t)+\frac{F_i(t)+F_i(t+\Delta t)}{2m_i}\Delta t.</span> 重复上述步骤，并在热化后统计所需物理量。</p>
</dd>
</dl>
</div>

### 题 6. 变分法与 Mathematica

<div class="exam-body" v-pre>
<p>有球对称势能函数 <span class="tex-math tex-display">\hat H=-\frac{\nabla^2}{2\mu}+ar^3,</span> 试探基函数为 <span class="tex-math tex-display">\Psi_0(r,\lambda)=\frac{\lambda^{3/2}}{\sqrt{\pi}}e^{-\lambda r},\qquad
\Psi_1(r,\lambda)=\frac{\lambda^{3/2}}{\sqrt{3\pi}}(3-2\lambda r)e^{-\lambda r}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出 <span class="tex-math">\lambda</span> 与 <span class="tex-math">a</span> 的量纲。</p>
<p><strong>【解答】</strong> 指数项要求 <span class="tex-math">\lambda r</span> 无量纲，因此 <span class="tex-math">[\lambda]=L^{-1}</span>。势能项 <span class="tex-math">ar^3</span> 具有能量量纲，故 <span class="tex-math">[a]=E\,L^{-3}</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>写出验证基函数归一化与正交性的 Mathematica 代码。</p>
<p><strong>【解答】</strong> 验证归一化与正交性的 Mathematica 代码可写为：</p>
<pre><code>$Assumptions = lambda &gt; 0 &amp;&amp; r &gt;= 0;
psi0[r_] := lambda^(3/2)/Sqrt[Pi] Exp[-lambda r];
psi1[r_] := lambda^(3/2)/Sqrt[3 Pi] (3 - 2 lambda r) Exp[-lambda r];
norm0 = FullSimplify[Integrate[4 Pi r^2 psi0[r]^2, {r, 0, Infinity}]]
norm1 = FullSimplify[Integrate[4 Pi r^2 psi1[r]^2, {r, 0, Infinity}]]
orth01 = FullSimplify[Integrate[4 Pi r^2 psi0[r] psi1[r], {r, 0, Infinity}]]</code></pre>
<p>运行结果应分别为 <span class="tex-math">1,1,0</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>写出用变分法计算系统基态能量上限的 Mathematica 代码。</p>
<p><strong>【解答】</strong> 对球对称函数，径向 Laplace 算子为 <span class="tex-math">\nabla^2\psi=\dfrac{1}{r^2}\dfrac{d}{dr}\Bigl(r^2\dfrac{d\psi}{dr}\Bigr)</span>。用 <span class="tex-math">\Psi_0</span> 作试探函数时，能量期望为 <span class="tex-math tex-display">E(\lambda)=\langle\Psi_0|\hat H|\Psi_0\rangle=\frac{\lambda^2}{2\mu}+\frac{15a}{2\lambda^3}.</span> 令 <span class="tex-math">dE/d\lambda=0</span>，可得 <span class="tex-math">\lambda^5=\dfrac{45a\mu}{2}</span>。对应 Mathematica 代码可写为：</p>
<pre><code>$Assumptions = lambda &gt; 0 &amp;&amp; a &gt; 0 &amp;&amp; mu &gt; 0 &amp;&amp; r &gt; 0;
psi0[r_] := lambda^(3/2)/Sqrt[Pi] Exp[-lambda r];
lap[u_] := 1/r^2 D[r^2 D[u, r], r];
Hpsi0 = -lap[psi0[r]]/(2 mu) + a r^3 psi0[r];
E0 = FullSimplify[Integrate[4 Pi r^2 psi0[r] Hpsi0, {r, 0, Infinity}]]
lambdaOpt = Solve[D[E0, lambda] == 0, lambda, Reals]
Emin = FullSimplify[E0 /. lambdaOpt[[1]]]</code></pre>
</dd>
</dl>
</div>

### 题 7. 机器学习

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>以下哪些选项是正确的：</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>无监督学习可以预言数据类别。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>随机梯度下降法需要更大样本完成训练。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>数据个数远多于特征数时为稀疏情形。</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>逻辑回归可以通过将 Softmax 函数作用线性回归实现。</p>
</dd>
<dt><span>(e)</span></dt>
<dd>
<p>决策树的末端叶子处 Gini 杂度为 0。</p>
</dd>
<dt><span>(f)</span></dt>
<dd>
<p>神经元网络反向传播用来计算代价函数梯度。</p>
</dd>
</dl>
<p><strong>【解答】</strong> a. ×；b. ×；c. ×；d. <span class="tex-math">\checkmark</span>；e. ×；f. <span class="tex-math">\checkmark</span>。</p>
<p>理由：无监督学习可发现簇结构，但没有标签时不能直接预言给定类别；随机梯度下降每步只用一个或小批样本，适合大样本问题，但不是“需要更大样本”；稀疏通常指特征向量中大量分量为零或特征数远多于样本数；多分类逻辑回归可由线性得分接 Softmax 实现；反向传播的核心用途就是高效计算代价函数对参数的梯度。若题目默认决策树完全生长到纯叶，则第 (e) 项也可作为理想情形下的正确表述；严格说，实际剪枝或停止条件下叶节点 Gini 杂度不一定为 0。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>写出决定系数公式，并说明如何用其判断训练优度。</p>
<p><strong>【解答】</strong> 决定系数为 <span class="tex-math tex-display">R^2=1-\frac{\sum_{i=1}^N(y_i-\hat y_i)^2}{\sum_{i=1}^N(y_i-\bar y)^2}.</span> 其中分子为残差平方和，分母为总平方和。<span class="tex-math">R^2</span> 越接近 <span class="tex-math">1</span>，说明模型解释的方差比例越高，训练拟合越好；<span class="tex-math">R^2=0</span> 表示与总是预测均值 <span class="tex-math">\bar y</span> 相当；<span class="tex-math">R^2&lt;0</span> 表示模型比均值预测还差。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>有如下数据集，用其训练一神经元网络对数据进行分类。写出具体流程、网络结构、代价函数与传递系数。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">数据 <span class="tex-math">X</span></th>
<th style="text-align: center;">标签</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">\{1,2,3\}</span></td>
<td style="text-align: center;">A</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\{2,3,5\}</span></td>
<td style="text-align: center;">A</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\{3,4,5\}</span></td>
<td style="text-align: center;">A</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\{7,8,9\}</span></td>
<td style="text-align: center;">A</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\{-1,2,3\}</span></td>
<td style="text-align: center;">B</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\{2,-4,5\}</span></td>
<td style="text-align: center;">B</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\{3,7,-9\}</span></td>
<td style="text-align: center;">B</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\{-2,8,-7\}</span></td>
<td style="text-align: center;">B</td>
</tr>
</tbody>
</table>
</div>
<p><strong>【解答】</strong> 可用一个三输入、单输出的逻辑神经元分类。把标签编码为 <span class="tex-math">A\to0,\ B\to1</span>。对样本 <span class="tex-math">x=(x_1,x_2,x_3)^T</span>，网络结构为 <span class="tex-math tex-display">z=w^Tx+b,\qquad \hat y=\sigma(z)=\frac{1}{1+e^{-z}}.</span> 代价函数可取二元交叉熵 <span class="tex-math tex-display">J(w,b)=-\frac1N\sum_{i=1}^N\bigl[y_i\ln\hat y_i+(1-y_i)\ln(1-\hat y_i)\bigr].</span> 传递函数取 Sigmoid；传递系数为权重 <span class="tex-math">w_1,w_2,w_3</span> 与偏置 <span class="tex-math">b</span>。训练流程为：整理数据并编码标签，初始化参数；前向传播计算 <span class="tex-math">\hat y_i</span>；计算 <span class="tex-math">J</span>；反向传播求 <span class="tex-math tex-display">\frac{\partial J}{\partial w}=\frac1N\sum_{i=1}^N(\hat y_i-y_i)x_i,\qquad
\frac{\partial J}{\partial b}=\frac1N\sum_{i=1}^N(\hat y_i-y_i);</span> 用学习率 <span class="tex-math">\alpha</span> 更新 <span class="tex-math">w\leftarrow w-\alpha\partial J/\partial w,\ b\leftarrow b-\alpha\partial J/\partial b</span>。迭代到收敛后，用阈值 <span class="tex-math">\hat y\ge0.5</span> 判为 B，否则判为 A。</p>
</dd>
</dl>
</div>
